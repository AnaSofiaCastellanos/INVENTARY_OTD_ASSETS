from flask import Blueprint, render_template
from app.models.CategoryModel import *

bp=Blueprint("categories",__name__)

@bp.route("/categories")
def showPage():
    categories = CategoryModel.getCategoryByActive()
    return render_template("categories/index.html", categories=categories)

@bp.route("/categories/create")
def showForm():
    return render_template("categories/create.html")