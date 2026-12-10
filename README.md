https://github.com/Veolzu/Cybersecurity-project

# Instructions for installation

## 1. Uv method:

This is the easiest and will be familiar to you, for example if you have taken Ohjelmistotuotanto course here at the University of Helsinki. First ensure that you have uv installed on your machine or install it by following [the uv installation instructions](https://studies.cs.helsinki.fi/ohtu/uv#asennus).

Secondly clone the project with (for example):

```
git clone https://github.com/Veolzu/Cybersecurity-project.git
```
then cd into the projectory with (for example)

```
cd Cybersecurity-project
```
Afterwards type

```
uv sync
```
followed by 

```
uv run python src/db_helper.py
```
and
```
uv run python src/index.py
```
The software should now be running at (just an example, flask should show the address when running `index.py`) `http://127.0.0.1:5001/`

## 2. The alternative method

Install a modern python version or ensure that you have one. This software has been tested at python 3.14 but is expected to work with 3.9+

I would highly encourage using virtual environments (although not mandatory).

First, make sure you are in the project directory. Make a virtual environment with:

```
python -m venv .venv
```

Activate it using the command for your operating system:

```
# Linux/macOS
source .venv/bin/activate
```

```
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```
# Windows Command Prompt
.venv\Scripts\activate.bat
```

Install Flask:

```
python -m pip install flask
```

Initialize the database, then start the application:

```
python src/db_helper.py
python src/index.py
```

The application should now be running at `http://127.0.0.1:5001/`.

**Note:** Running `db_helper.py` recreates `database.db`, deleting any existing database contents. Run it only when you want to initialize or reset the database.


This project used the 2021 list (with the addition of CSRF, as allowed per the material). The point of this hypotethical website (in general) is to function as review website for a singular game. Each user is allowed only one review and they can edit/delete it. 

FLAW 1: BROKEN ACCESS CONTROL
https://github.com/Veolzu/Cybersecurity-project/tree/main/src/app.py#L130

The first flaw is of the type broken access control. In this version of the app, the user is able to use the GET method to bypass the protections put inside the POST METHOD (checking user_id and csrf tokens). By a sending (for example) a fetch request in the console the user is able to delete other people's reviews by guessing or otherwise obtaining their user_id (see flaw 2 or for example a database leak), as seen in the screenshot. This should obviously not be possible as users should only be allowed to remove their own reviews. 

To test this I opened developer tools on mozilla and pasted the following, pressed enter and refreshed the page: 

(change {x} to the user_id that you want to delete, for example http://127.0.0.1:5001/1/delete)

fetch('http://127.0.0.1:5001/{x}/delete',
{ method: 'GET'})
.then(res => res.text())
.then(console.log);

Depending on if the fix has been commented out it should remove the review or block it and send back a 500 INTERNAL SERVER ERROR. 


To fix this flaw simply remove the GET method from the remove_rating() function (lines 118, and if statement on 130). There is currently no reason to use a GET method here and certainly not without the protections of login and checking csrf.

FLAW 2: Injection 
https://github.com/Veolzu/Cybersecurity-project/tree/main/src/rating_forum.py#L55
The second flaw is a fairly simple sql injection flaw in the search function of the website. The unsafe version of the search does not use the required parametrized version of sql queries (preventing compiling user input into sql). Instead the unsafe version simply uses f-strings as provided by python and this lets the user inject unsafe input that is then compiled into an sql query. The statement does at least use the SELECT keywoard and the sql function execute prevents the execution of multiple different statements (SO INSERT statements are not possible). Nevertheless the user is able to with the following query:

' and 1=0 UNION SELECT  u.username, u.password_hash, r.id, u.id FROM users u, ratings r--

to query all username, user_id and password_hash information from the database. This used in conjuction with (for example) flaws 1 or 4 could result in large damage as gaining access to user_id's lets people target the reviews they want to remove or (even worse) gaining access to the weakly hashed passwords (in flaw 4) they could endanger user security with various collision attacks. 


To fix this flaw simply comment or remove line 55 from rating_forum.py (return unsafe_search(keyword)). This lets the function use the safe version of the sql query (with parametrized inputs)


FLAW 3: Identification and Authentication Failures 
https://github.com/Veolzu/Cybersecurity-project/tree/main/src/app.py#L75

This flaw allows users to submit weak passwords in the registration process, resulting in weak user security. It is not entirely agreed as to what are strong passwords but in the current version of the code (without comments) the only requirement is not an empty string. Nevertheless this is clearly not enough. The screenshots show a registration attempt with username "admin" and password "admin". This is possible in the current version but not possible in the fixed version (take the comments out)

To fix this: Uncomment the if statements on lines 75 and 78. These check password length and that they are not the same as the username. 


FLAW 4: Cryptographic failures
https://github.com/Veolzu/Cybersecurity-project/tree/main/src/users.py#L8

In this flaw the website uses a very old hashing method, MD5. MD5 is famously known as very vulnerable to collision attacks and even modern laptops can generate files that end up with the same hashes in seconds. The screenshots show the difference in the hashes between the generation methods. In addition this use of MD5 does not use any salting which means the same passwords end up with the same hashes

To fix: remove comment sign from the line 8 and remove/comment out the if statement on line 23. This uses (by default) the scrypt:32768:8:1 method for hashing and is not vulnerable to any known collision attacks and uses salting by default (unlike md5) 

FLAW 5: CSRF
https://github.com/Veolzu/Cybersecurity-project/tree/main/src/app.py#L75
The fifth flaw is a lack of csrf in the edit_rating() function. This is a rather fundamental flaw but rarely seen in modern websites. In this case it allows (when the user is logged into the website) to for example open a malicious site that in the backend sends post request to edit the user's review to what they want. This could be for example used to artificially inflate (or deflate) a game's score by hijacking peoples reviews.

To test this I opened developer tools on mozilla (while logged in as someone) and pasted the following, pressed enter and refreshed the page

fetch('http://127.0.0.1:5001/edit_rating', {
  method: 'POST',
	body: new URLSearchParams({ content: 'peak', rating: '10' })})
.then(res => res.text())
.then(console.log);

Depending on if the fix has been commented out it should either edit the review or block it and send 500 INTERNAL SERVER ERROR. 

To fix: The form already contains the csrf token so all that is need is to remove the comment sign from line 109 (check_csrf(request)). This checks the token submitted by the form against the csrf token stored in the session. 