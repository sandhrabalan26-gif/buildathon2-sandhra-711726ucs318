"""
My Buildathon 2 project (Flask)
TODO: change this line to your project name

Run (terminal inside the project-flask folder):
    python app.py
Then open http://127.0.0.1:8000   (Ctrl+C to stop)

This boilerplate already works: a home page with a form that adds items to a list,
plus an About page. Replace the example parts with YOUR idea.

Folders:
    templates/   your HTML pages (base.html = the shared layout)
    static/      your CSS (and images)
"""
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# ---------- Data ----------
# A simple list instead of a database. It's emptied when the server restarts, which is fine for today.
# TODO: rename it and store what your app needs (dicts are handy: {"name": ..., "rating": ...})
items = []
MAX_SEATS=25

# ---------- Pages ----------
@app.route("/")
def home():
    # TODO: pass whatever your page needs to show
    return render_template("index.html", items=items, max_seats=MAX_SEATS)


@app.route("/add", methods=["POST"])
def add():
    # The form's <input name="item"> arrives here
    name= request.form.get("name", "").strip()
    dept= request.form.get("dept", "").strip()
    if name and dept and len(items)<MAX_SEATS:
        items.append({"name": name, "dept":dept})
    return redirect(url_for("home"))   # go back to the home page


@app.route("/about")
def about():
    return render_template("about.html")


# TODO: add your own routes here, for example:
# @app.route("/stats")
# def stats():
#     return render_template("stats.html", ...)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
