from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "bankshield123"

users = {}

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/create")
def create():
    return render_template("create.html")

@app.route("/register", methods=["POST"])
def register():
    email = request.form["email"]
    password = request.form["password"]
    users[email] = password
    return redirect("/")

@app.route("/auth", methods=["POST"])
def auth():
    email = request.form["email"]
    password = request.form["password"]

    if email in users and users[email] == password:
        session["user"] = email
        return redirect("/dashboard")

    return render_template("login.html", error="Invalid Login")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect("/")

    duration = int(request.form["duration"])
    sent = int(request.form["src_bytes"])
    received = int(request.form["dst_bytes"])
    attempts = int(request.form["count"])

    # Risk Logic
    if (
        attempts > 10 or
        sent > 5000 or
        received > 5000 or
        (duration < 15 and attempts > 5)
    ):
        result = "High Risk Session Detected 🚨"
    else:
        result = "Secure Session Confirmed ✅"

    return render_template("index.html", prediction=result)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)