from flask import Blueprint, render_template, request

bp=Blueprint("suppliers",__name__)

@bp.route("/suppliers")
def showPage():
    return render_template("suppliers/index.html")

@bp.route("/suppliers/create")
def showForm():
    return render_template("suppliers/create.html")