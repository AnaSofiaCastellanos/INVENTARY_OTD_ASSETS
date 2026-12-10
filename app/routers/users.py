from flask import Blueprint, render_template, request
from app.models.UserModel import *

bp=Blueprint("users",__name__)

@bp.route("/users")
def showPage():
    users = UserModel.getAllUsers()
    return render_template("users/index.html", users=users)

@bp.route("/users/create")
def showForm():
    return render_template("users/create.html")