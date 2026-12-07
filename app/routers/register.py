from flask import Blueprint, render_template, request
from werkzeug.security import generate_password_hash
from app.models import UserModel

bp=Blueprint("register", __name__)

@bp.route("/register")
def showForm():
    return render_template("form_access/create.html")

@bp.post("/create")
def createUser():
    if request.method=="POST":                   
        name:str = request.form("name","")
        email:str = request.form("email","").strip().lower()
        role:str = request.form("role", "")
        password:str = request.form("password", "")

        if not name or not email or not role or not password:
            return render_template("/register")

        password_hash=generate_password_hash(password)

        user_id=UserModel(name, email, password_hash, role)

        if user_id==False:
            return render_template("errors/")

        render_template("/login")
    render_template("/register")


        














