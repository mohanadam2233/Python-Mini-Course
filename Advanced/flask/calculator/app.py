from flask import Flask, render_template, request

app = Flask(__name__)

# Store the current display value
display = ""

@app.route("/", methods=["GET", "POST"])
def index():
    global display
    if request.method == "POST":
        button = request.form.get("button")

        if button == "C":
            display = ""
        elif button == "=":
            try:
                display = str(eval(display))
            except:
                display = "Error"
        else:
            display += button

    return render_template("calculator.html", display=display)

if __name__ == "__main__":
    app.run(debug=True)
