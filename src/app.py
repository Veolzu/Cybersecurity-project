
from flask import flash, redirect, render_template, request

from config import app

import rating_forum

@app.route("/")

def index():
    ratings = rating_forum.get_ratings()
    return render_template("index.html", ratings = ratings)


