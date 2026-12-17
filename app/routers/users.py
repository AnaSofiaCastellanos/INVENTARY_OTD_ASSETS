from flask import Blueprint, render_template, request, redirect, url_for,session
from werkzeug.security import generate_password_hash
from app.models.UserModel import *
from app.models.LogModel import *

bp=Blueprint("users",__name__)
log_model=LogModel()

@bp.route("/users")
def showPage():
    users = UserModel.getAllUsers()
    return render_template("users/index.html", users=users, username=session["user_name"])

@bp.route("/users/create")
def showForm():
    return render_template("users/create.html", username=session["user_name"])

@bp.post("/users/create")
def createUser():
    name=request.form.get("name", "").strip()
    email=request.form.get("email", "").strip().lower()
    role=request.form.get("role", "").strip()
    password=request.form.get("password", "")

    if not name or not email or not role or not password:
        log_model.create(session["user_id"],"Creación","Intento fallido al crear un nuevo usuario", "users", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"),400

    user_exists=UserModel.getUserByEmail(email)

    if user_exists:
        log_model.create(session["user_id"],"Creación","Intento fallido al crear un nuevo usuario", "users", "Ya se encuentra registrado")
        return render_template("errors/user_exists.html"), 409

    user_model=UserModel(name, email, generate_password_hash(password), role)
    user_id=user_model.createUser()

    if user_id:
        log_model.create(session["user_id"],"Creación","Creación del usuario N°" + str(user_id) + " exitosa", "users")
        return redirect(url_for("users.showPage"))
    else:
        log_model.create(session["user_id"],"Creación","Falla al crear un nuevo usuario", "users", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/users/update-to-operator/<int:id>")
def updateRoleAdmin(id:int):
    user=UserModel.getUserById(id)

    if not user:
        log_model.create(session["user_id"],"Cambio de rol","Intento fallido al cambiar el rol de un usuario inexistente N° " + str(id), "users")
        return render_template("errors/not_found.html"),404

    if user["role"] != "admin":
        log_model.create(session["user_id"],"Cambio de rol","Intento fallido al cambiar a rol operativo al usuario N°" + str(id), "users", "El usuario no es administrador")
        return render_template("errors/invalid_value.html"),400

    new_role="operador"
    result=UserModel.updateRole(user["id"], new_role)

    if result:
        log_model.create(session["user_id"],"Cambio de rol","Cambio a rol operativo al usuario N°" + str(id) + " exitoso", "users")
        return redirect(url_for("users.showPage"))
    else:
        log_model.create(session["user_id"],"Cambio de rol","Falla al cambiar a rol operativo al usuario N°" + str(id), "users", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400


@bp.post("/users/update-to-admin/<int:id>")
def updateRoleOperator(id:int):
    user=UserModel.getUserById(id)

    if not user:
        log_model.create(session["user_id"],"Cambio de rol","Intento fallido al cambiar el rol de un usuario inexistente N° " + str(id), "users")
        return render_template("errors/not_found.html"),404

    if user["role"] != "operador":
        log_model.create(session["user_id"],"Cambio de rol","Intento fallido al cambiar a rol administrativo al usuario N°" + str(id), "users", "El usuario no es operador")
        return render_template("errors/invalid_value.html"),400

    new_role="admin"
    result= UserModel.updateRole(user["id"], new_role)

    if result:
        log_model.create(session["user_id"],"Cambio de rol","Cambio a rol administrativo al usuario N°" + str(id) + " exitoso", "users")
        return redirect(url_for("users.showPage"))
    else:
        log_model.create(session["user_id"],"Cambio de rol","Falla al cambiar a rol administrativo al usuario N°" + str(id), "users", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/users/deactivate/<int:id>")
def updateStatusDeactivate(id:int):
    user=UserModel.getUserById(id)

    if not user:
        log_model.create(session["user_id"],"Inactivación","Intento fallido al inactivar un usuario inexistente N° " + str(id), "users")
        return render_template("errors/not_found.html"),404

    result=UserModel.updateStatus(user["id"], 0)

    if result:
        log_model.create(session["user_id"],"Inactivación","Inactivación del usuario N°" + str(id) + " exitosa", "users")
        return redirect(url_for("users.showPage"))
    else:
        log_model.create(session["user_id"],"Inactivación","Falla al inactivar el usuario N°" + str(id), "users", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/users/activate/<int:id>")
def updateStatusActivate(id:int):
    user=UserModel.getUserById(id)

    if not user:
        log_model.create(session["user_id"],"Activación","Intento fallido al activar un usuario inexistente N° " + str(id), "users")
        return render_template("errors/not_found.html"),404

    result=UserModel.updateStatus(user["id"], 1)

    if result:
        log_model.create(session["user_id"],"Activación","Activación del usuario N°" + str(id) + " exitosa", "users")
        return redirect(url_for("users.showPage"))
    else:
        log_model.create(session["user_id"],"Activación","Falla al activar el usuario N°" + str(id), "users", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400