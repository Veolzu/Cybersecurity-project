from flask import flash, redirect, render_template, request, session, Flask, abort
import secrets


import rating_forum
import users
import secret_key

app = Flask(__name__)
app.secret_key = secret_key.SECRET_KEY

def forbidden():
    abort(403)

def not_found():
    abort(404)

def require_login():
    if "user_id" not in session:
        forbidden()

def check_csrf(req):
    if req.form["csrf_token"] != session["csrf_token"]:
        forbidden()


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        if "user_id" in session:
            return redirect("/")
        return render_template("login.html", filled={})

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        user_id = users.check_login(username, password)
        if user_id:
            session["user_id"] = user_id
            session["csrf_token"] = secrets.token_hex(16)
            session["username"] = username
            flash("login successful!")
            return redirect("/")
        filled = {"username": username}
        flash("Error: Incorrect username or password")
        return render_template("login.html", filled=filled)

@app.route("/logout")
def logout():
    del session["user_id"]
    del session["csrf_token"]
    del session["username"]
    return redirect("/")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html", filled={})

    if request.method == "POST":
        username = request.form["username"]
        password1 = request.form["password1"]
        password2 = request.form["password2"]
        filled = {"username": username}
        if password1 != password2:
            flash("Error: The passwords are not the same")
            return render_template("register.html", filled=filled)
        if password1 == "" and password2 == "":
            flash("Error: Password field can't be empty")
            return render_template("register.html", filled=filled)
        if username == "":
            flash("Error: username field can't be empty")
            return render_template("register.html", filled=filled)
        #if username == password1:
            flash("Error: username and password can't be the same")
            return render_template("register.html", filled=filled)
        #if len(password1 <= 8):
            flash("Error: Password too short")
            return render_template("register.html", filled=filled)
        success = users.create_user(username, password1)
        if success:
            flash("Registration was succesful, you can now log in")
            return redirect("/login")
        flash("Error: username is already taken")
    return redirect("/")

@app.route("/add_rating", methods=["POST"])
def add_rating():
    if request.method == "POST":
        require_login()
        check_csrf(request)
        content = request.form["content"]
        user_id = session["user_id"]
        rating = request.form["rating"]

        if rating_forum.get_rating_by_user(user_id):
            flash("You already have uploaded an review. Please edit your existing one.")

        if not rating_forum.add_rating(content, rating, user_id):
            flash("Something went wrong with uploading the review")
        return redirect("/")


@app.route("/edit_rating", methods=["POST"])
def edit_rating():
    if request.method == "POST":
        require_login()
        #check_csrf(request)
        content = request.form["content"]
        user_id = session["user_id"]
        rating = request.form["rating"]
        rating_forum.remove_rating_by_user(user_id)
        if not rating_forum.add_rating(content, rating, user_id):
            flash("Something went wrong with uploading the review")
        return redirect("/")

@app.route("/<user_id>/delete", methods=["GET", "POST"])
def remove_rating(user_id):
    if request.method == "POST":
        require_login()
        if session["user_id"] != user_id:
            forbidden()
        check_csrf(request)
        try:
            rating_forum.remove_rating_by_user(user_id)
        except KeyError:
            flash(f"No reference with key '{user_id}'")
        return redirect("/")
    if request.method == "GET":
        try:
            rating_forum.remove_rating_by_user(user_id)
        except KeyError:
            flash(f"No reference with key '{user_id}'")
        return redirect("/")    

@app.route("/search", methods=["POST"])
def search():
    if request.method == "POST":
        query = request.form["query"]
        ratings = rating_forum.get_ratings_by_search(query)
        has_review = False
        rating = None
        username = None
        if "user_id" in session:
            if rating_forum.get_rating_by_user(session["user_id"]):
                has_review = True
                rating = rating_forum.get_rating_by_user(session["user_id"])[0]
                print(rating["content"],(rating["rating"]))
            username = session["username"]
        return render_template("index.html", ratings = ratings, has_review = has_review, old_rating = rating, username=username, query=query)


@app.route("/")
def index():
    ratings = rating_forum.get_ratings()
    has_review = False
    rating = None
    username = None
    if "user_id" in session:
        if rating_forum.get_rating_by_user(session["user_id"]):
            has_review = True
            rating = rating_forum.get_rating_by_user(session["user_id"])[0]
            print(rating["content"],(rating["rating"]))
        username = session["username"]
    return render_template("index.html", ratings = ratings, has_review = has_review, old_rating = rating, username=username)
