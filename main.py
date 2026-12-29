from repo import UserRepo
from model.User import User
from flask import Flask, render_template, request, redirect, session
from services.UserService import * 


app = Flask(__name__)
app.secret_key = "hi"

@app.route("/greeting")
def greeting():
    return "hi"

@app.route("/login-form" , methods = ["POST"])
def loginForm():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")
    return redirect("/greeting")

@app.route("/signup-form" , methods = ["POST"])
def signupForm():
    username = request.form.get("username")
    password = request.form.get("password")

    message , user = createUser(username , password)

    if user == None:
        session["error_message"] = message.capitalize()
        return redirect("/signup")
    else:
        return redirect("/home")
    
 

@app.route("/signup" , methods = ["GET"])
def signup():
    return render_template("signup.html")

@app.route("/login" , methods = ["GET"])
def login():
    return render_template("login.html")

app.run()