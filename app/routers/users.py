from flask import Blueprint, render_template, request

bp=Blueprint("users",__name__)

@bp.route("/users")
def showPage():
    return render_template("users/index.html")

@bp.route("/users/create")
def showForm():
    return render_template("users/create.html")