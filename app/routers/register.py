from flask import Blueprint, redirect, render_template, request, url_for
from werkzeug.security import generate_password_hash
from app.models.UserModel import UserModel

bp=Blueprint("register", __name__)

@bp.route("/register")
def showForm():
    return render_template("form_access/create.html")

@bp.post("/register")
def createUser():
    if request.method=="POST":                   
        name:str = request.form.get("name","")
        email:str = request.form.get("email","").strip().lower()
        role:str = request.form.get("role", "")
        password:str = request.form.get("password", "")

        if not name or not email or not role or not password:
            return render_template("errors/missing_fields.html")

        user_model=UserModel(name, email, "", role)
        existing_user=user_model.getUserByEmail(email)

        if existing_user:
            return render_template("errors/already_exists.html")

        password_hash=generate_password_hash(password)
        user_model.password_hash=password_hash

        user_id=user_model.createUser()

        if user_id==False:
            return render_template("errors/not_saved.html")

        return redirect(url_for("auth.showForm"))
    return redirect(url_for("register.showForm"))










