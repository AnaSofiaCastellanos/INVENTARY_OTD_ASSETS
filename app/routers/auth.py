from flask import Blueprint, render_template

bp=Blueprint("auth",__name__)

@bp.route("/login")
def showForm():
    return render_template("form_access/login.html")
