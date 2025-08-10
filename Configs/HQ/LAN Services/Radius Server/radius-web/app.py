from flask import Flask, render_template, request, redirect, session, url_for
import os

app = Flask(__name__)
app.secret_key = "radius123"  # استخدم قيمة قوية في الحقيقة

USERS_FILE = "/etc/freeradius/3.0/users"

def read_users():
    users = []
    with open(USERS_FILE, "r") as f:
        for line in f:
            if line.strip() and not line.strip().startswith("#") and "Cleartext-Password" in line:
                parts = line.strip().split()
                username = parts[0]
                password = parts[-1].strip('"')
                users.append({"username": username, "password": password})
    return users

def write_users(users):
    with open(USERS_FILE, "w") as f:
        for user in users:
            f.write(f'{user["username"]} Cleartext-Password := "{user["password"]}"\n')

def is_authenticated():
    return "username" in session

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        users = read_users()
        for u in users:
            if u["username"] == username and u["password"] == password:
                session["username"] = username
                return redirect(url_for("index"))
        return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect("/login")

@app.route("/")
def index():
    if not is_authenticated():
        return redirect("/login")
    users = read_users()
    return render_template("index.html", users=users)

@app.route("/add", methods=["POST"])
def add():
    if not is_authenticated():
        return redirect("/login")
    username = request.form["username"]
    password = request.form["password"]
    users = read_users()
    users.append({"username": username, "password": password})
    write_users(users)
    os.system("killall -HUP freeradius")
    return redirect("/")

@app.route("/delete/<username>")
def delete(username):
    if not is_authenticated():
        return redirect("/login")
    users = read_users()
    users = [u for u in users if u["username"] != username]
    write_users(users)
    os.system("killall -HUP freeradius")
    return redirect("/")

@app.route("/edit/<username>", methods=["POST"])
def edit(username):
    if not is_authenticated():
        return redirect("/login")
    new_password = request.form["password"]
    users = read_users()
    for u in users:
        if u["username"] == username:
            u["password"] = new_password
    write_users(users)
    os.system("killall -HUP freeradius")
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)