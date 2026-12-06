
from flask import flash, redirect, render_template, request
from config import app


@app.route("/")

def index():

    return render_template(
        "index.html"
    )


