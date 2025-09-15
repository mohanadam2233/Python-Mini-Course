from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Home page with form
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        return redirect(url_for("hello", name=name))
    return render_template("index.html")

# Dynamic greeting page
@app.route("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name)

# About page
@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
