from flask import Blueprint, redirect, render_template, request, session, url_for
import random
from werkzeug.security import check_password_hash
from app.models.UserModel import UserModel
from app.models.LogModel import LogModel

bp=Blueprint("auth",__name__)
log_model=LogModel()

@bp.route("/")
def showForm():
    return render_template("form_access/login.html")

@bp.post("/auth")
def login(): 
    if request.method=="POST":
        email=request.form.get("correo", "").strip().lower()
        password=request.form.get("password", "")
        
        if not email or not password:
            log_model.create(None,"Autenticación","Acceso denegado al aplicativo con el correo " + email, " users","Campos obligatorios incompletos")
            return render_template("errors/missing_fields.html"),400
        
        user_model=UserModel("", email,"","")

        user=user_model.getUserByEmail(email)

        if not user:
            log_model.create(None,"Autenticación","Acceso denegado al aplicativo con el correo " + email, " users","Usuario no registrado")
            return render_template("errors/invalid_credentials.html"),401

        if user["access_attempts"] <= 0:
            log_model.create(user["id"],"Autenticación","Acceso denegado por bloqueo de cuenta del usuario N°" + str(user["id"]), "users")
            return render_template("errors/user_blocked.html"),403

        if user["active"] == 0:
            log_model.create(user["id"],"Autenticación","Acceso denegado por cuenta inactiva del usuario N°" + str(user["id"]), "users")
            return render_template("errors/inactive_user.html"),403

        password_ok = check_password_hash(user["password_hash"], password)

        if not password_ok:
            attempts = user["access_attempts"] - 1
            user_model.updateAccessAttempts(user["id"], attempts)

            if attempts <= 0:
                user_model.updateStatus(user["id"],0)
                log_model.create(user["id"],"Autenticación","Acceso denegado por bloqueo de cuenta del usuario N°" + str(user["id"]), "users")

                return render_template("errors/user_blocked.html"),403
            
            log_model.create(user["id"],"Autenticación","Acceso denegado por credenciales incorrectas del usuario N°" + str(user["id"]), "users")
            return render_template("errors/invalid_credentials.html"),401
        
        user_model.updateAccessAttempts(user["id"], 3)

        session.clear()
        session.permanent = True

        if user and password_ok and user ["role"] == "admin":
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            session["user_role"] = user["role"]

            log_model.create(user["id"],"Autenticación","Acceso válido al aplicativo administrativo del usuario N°" + str(user["id"]), "users")

            return redirect(url_for("dashboard.showPage"))  
        
        elif user and password_ok and user ["role"]=="operador":
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            session["user_role"] = user["role"]

            log_model.create(user["id"],"Autenticación","Acceso válido al aplicativo operativo del usuario N°" + str(user["id"]), "users")

            return redirect(url_for("dashboard.showPage"))   
          
    log_model.create(None, "Acceso inválido","Acceso no permitido al aplicativo operativo", "users","Usuario no registrado trato de ingresar al formulario de manera no permitida")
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
    log_model.create(session.get("user_id"),"Cierre de sesión exitosa","Cierre de sesión de la cuenta del usuario", "users")

    session.clear()
    return redirect(url_for("auth.showForm"))

