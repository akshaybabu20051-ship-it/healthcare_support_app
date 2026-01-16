from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    response = ""
    if request.method == "POST":
        name = request.form["name"]
        issue = request.form["issue"]

        # Automation: auto-response
        response = f"Thank you {name}, your request has been received. Our team will contact you soon."

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)
