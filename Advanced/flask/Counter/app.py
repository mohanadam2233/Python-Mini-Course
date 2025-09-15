from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

counter = 0
saved_counts = []

@app.route("/", methods=["GET", "POST"])
def index():
    global counter, saved_counts

    if request.method == "POST":
        action = request.form.get("action")

        if action == "count":
            counter += 1
        elif action == "save":
            saved_counts.append(counter)
        elif action == "clear":
            counter = 0

        return redirect(url_for('index'))  # reload page after POST

    return render_template("counter.html", counter=counter, saved_counts=saved_counts)

if __name__ == "__main__":
    app.run(debug=True)
