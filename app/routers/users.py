from flask import Blueprint, render_template, request, redirect, url_for
from app.models.UserModel import *

bp=Blueprint("users",__name__)

@bp.route("/users")
def showPage():
    users = UserModel.getAllUsers()
    return render_template("users/index.html", users=users)

@bp.route("/users/create")
def showForm():
    return render_template("users/create.html")

@bp.post("/users/create")
def createUser():
    name=request.form.get("name")
    email=request.form.get("email")
    role=request.form.get("role")
    password=request.form.get("password")

    if not name or not email or not role or not password:
        return render_template("errors/missing_fields.html"),400

    user_exists=UserModel.getUserByEmail(email)

    if user_exists:
        return render_template("errors/user_exists.html"), 409

    user_id=UserModel.createUser()

    if user_id:
        return redirect(url_for("users.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400

@bp.post("/users/update-to-operator/<int:id>")
def updateRoleAdmin(id:int):
    user=UserModel.getUserById(id)

    if not user:
        return render_template("errors/not_found.html"),404

    if user["role"] != "admin":
        return render_template("errors/invalid_value.html"),400
    
    new_role="operador"
    result=UserModel.updateRole(user["id"], new_role)

    if result:
        return redirect(url_for("users.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400
    

@bp.post("/users/update-to-admin/<int:id>")
def updateRoleOperator(id:int):
    user=UserModel.getUserById(id)

    if not user:
        return render_template("errors/not_found.html"),404

    if user["role"] != "operador":
        return render_template("errors/invalid_value.html"),400
    
    new_role="admin"
    result= UserModel.updateRole(user["id"], new_role)

    if result:
        return redirect(url_for("users.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400
    
@bp.post("/users/deactivate/<int:id>")
def updateStatusDeactivate(id:int):
    user=UserModel.getUserById(id)

    if not user:
        return render_template("errors/not_found.html"),404
    
    result=UserModel.updateStatus(user["id"], 0)

    if result:
        return redirect(url_for("users.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400

@bp.post("/users/activate/<int:id>")
def updateStatusActivate(id:int):
    user=UserModel.getUserById(id)

    if not user:
        return render_template("errors/not_found.html"),404
    
    result=UserModel.updateStatus(user["id"], 1)

    if result:
        return redirect(url_for("users.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400