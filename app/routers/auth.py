from flask import Blueprint, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash
from app.models.UserModel import UserModel

bp=Blueprint("auth",__name__)

@bp.route("/")
def showForm():
    return render_template("form_access/login.html")

@bp.post("/auth")
def login(): 
    if request.method=="POST":
        email=request.form.get("correo", "").strip().lower()
        password=request.form.get("password", "")

        if not email or not password:
            return render_template("errors/missing_fields.html"),400
        
        user_model=UserModel("", email,"","")

        user=user_model.getUserByEmail(email)

        if not user:
            return render_template("errors/invalid_credentials.html"),401

        if user["access_attempts"] <= 0:
            return render_template("errors/user_blocked.html"),403

        if user["active"] == 0:
            return render_template("errors/inactive_user.html"),403

        password_ok = check_password_hash(user["password_hash"], password)

        if not password_ok:
            attempts = user["access_attempts"] - 1
            user_model.updateAccessAttempts(user["id"], attempts)

            if attempts <= 0:
                user_model.inactiveUser(user["id"])
                return render_template("errors/user_blocked.html"),403

            return render_template("errors/invalid_credentials.html"),401
        
        user_model.updateAccessAttempts(user["id"], 3)

        if user and password_ok and user ["role"] == "admin":
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            session["user_role"] = user["role"]

            return redirect(url_for("dashboard.showForm"))  
        
        elif user and password_ok and user ["role"]=="operador":
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            session["user_role"] = user["role"]

            return redirect(url_for("dashboard.showForm"))        
    return redirect(url_for("auth.showForm"))

@bp.route("/forgot-password")
def showForgotPasswordPage():
    return render_template("form_access/forgot_password.html")

@bp.route("/recovery-sent")
def showRecoverySentPage():
    return render_template("form_access/recovery_sent.html")

@bp.route("/reset-password")
def showResetPasswordPage():
    return render_template("form_access/reset_password.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.showForm"))

