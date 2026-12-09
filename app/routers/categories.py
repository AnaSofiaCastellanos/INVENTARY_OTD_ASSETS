from flask import Blueprint, render_template

bp=Blueprint("categories",__name__)

@bp.route("/categories")
def showPage():
    return render_template("categories/index.html")

@bp.route("/categories/create")
def showForm():
    return render_template("categories/create.html")