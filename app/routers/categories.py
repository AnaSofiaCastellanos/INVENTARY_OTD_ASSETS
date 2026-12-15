from flask import Blueprint, redirect, render_template, request, url_for
from app.models.CategoryModel import *

bp=Blueprint("categories",__name__)

@bp.route("/categories")
def showPage():
    categories = CategoryModel.getAllCategories()
    return render_template("categories/index.html", categories=categories)

@bp.route("/categories/create")
def showForm():
    return render_template("categories/create.html")

@bp.route("/categories/update/<int:id>")
def showFormUpdate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        return render_template("errors/not_found.html"),404
    
    return render_template("categories/update.html", category=category)

@bp.post("/categories/deactivate/<int:id>")
def updateStatusDeactivate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        return render_template("errors/not_found.html"),404
    
    CategoryModel.updateStatus(category["id"], 0)
    return redirect(url_for("categories.showPage", category=category))

@bp.post("/categories/activate/<int:id>")
def updateStatusActivate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        return render_template("errors/not_found.html"),404

    CategoryModel.updateStatus(category["id"], 1)
    return redirect(url_for("categories.showPage", category=category))

@bp.post("/categories/create")
def createCategory():
    name = request.form.get("name", "").strip()
    control = request.form.get("control", "").strip()

    if not name or not control:
        return render_template("errors/missing_fields.html"), 400

    category_model = CategoryModel(name, control)
    category_id = category_model.createCategory(name, control)

    if category_id:
        return redirect(url_for("categories.showPage"))
    else:
        return render_template("errors/category_exists.html"), 409

@bp.post("/categories/update/<int:id>")
def updateCategory(id):
    name = request.form.get("name", "").strip()
    control = request.form.get("control", "").strip()

    if not name or not control:
        return render_template("errors/missing_fields.html"), 400

    category_model = CategoryModel(name, control)
    category_id = category_model.updateCategory(id, name, control)

    if category_id:
        return redirect(url_for("categories.showPage"))
    else:
        return render_template("errors/category_exists.html"), 409


