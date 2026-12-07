from flask import Blueprint, render_template, request

bp=Blueprint("users",__name__)

@bp.route("/users")
def showForm():
    return render_template("users/index.html")