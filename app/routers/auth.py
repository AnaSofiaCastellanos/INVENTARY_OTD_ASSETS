from flask import Blueprint, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash 
from app.models.UserModel import UserModel

bp=Blueprint("auth",__name__)

@bp.route("/auth")
def showForm():
    return render_template("form_access/login.html")

@bp.post("/auth")
def login(): 
    if request.method=="POST":
        email=request.form.get("correo", "").strip()
        password=request.form.get("password", "")

        if not email or not password:
            return render_template("errors/missing_fields.html")
        
        user_model=UserModel.getUserByEmail(email)
        if not user_model:
            print(user_model)
            return render_template("errors/invalid_credentials.html")
   

        password_hash = check_password_hash(user_model["password_hash"], password)

        if not password_hash:
            print(password_hash)
            return render_template("errors/invalid_credentials.html")

        if user_model and password_hash and user_model ["role"] == "admin":
            session["user_id"] = user_model["id"]
            session["user_name"] = user_model["name"]
            session["user_email"] = user_model["email"]
            session["user_role"] = user_model["role"]

            return redirect(url_for("dashboard.showForm"))
        
    return redirect(url_for("auth.showForm"))




