from flask import Blueprint,render_template

from app.models.VariantsModel import *
from app.models.CategoryModel import *

categories=CategoryModel.getAllCategories()

bp=Blueprint("variants", __name__)

@bp.route("/variants")
def showPage():
    variants = VariantsModel.getAllVariants()
    return render_template("variants/index.html", variants=variants, categories=categories)

@bp.route("/variants/create")
def showForm():
    return render_template("variants/create.html")