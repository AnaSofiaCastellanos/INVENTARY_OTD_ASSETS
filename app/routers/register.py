from flask import Blueprint, render_template, request
from werkzeug.security import generate_password_hash
from app.models.UserModel import UserModel

bp=Blueprint("register", __name__)

@bp.route("/register")
def showForm():
    return render_template("form_access/create.html")

@bp.post("/create")
def createUser():
    if request.method=="POST":                   
        name:str = request.form.get("name","")
        email:str = request.form.get("email","").strip().lower()
        role:str = request.form.get("role", "")
        password:str = request.form.get("password", "")

        if not name or not email or not role or not password:
            return render_template("/register")

        password_hash=generate_password_hash(password)

        user=UserModel(name, email, password_hash, role)
        user_id=user.createUser()

        if user_id==False:
            return render_template("errors/not_saved.html")

        return render_template("form_access/login.html")
    return render_template("form_access/create.html")


        














