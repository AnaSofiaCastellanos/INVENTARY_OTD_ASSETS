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

@bp.post("/categories/create")
def createCategory():
    name = request.form.get("name", "").strip()
    control = request.form.get("control", "").strip()

    if not name or not control:
        return render_template("errors/missing_fields.html"), 400

    categoy_exists=CategoryModel.getCategoryName(name)

    if(categoy_exists):
        return render_template("errors/category_exists.html"), 409

    category_id = CategoryModel.createCategory(name, control)

    if category_id:
        return redirect(url_for("categories.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400

@bp.post("/categories/update/<int:id>")
def updateCategory(id:int):
    name = request.form.get("name", "").strip()
    control = request.form.get("control", "").strip()

    if not name :
        return render_template("errors/missing_fields.html"), 400

    categoy_exists=CategoryModel.getCategoryName(name)
    
    if(categoy_exists):
        return render_template("errors/category_exists.html"), 409
    
    category= CategoryModel.updateCategory(id, name, control)

    if category:
        return redirect(url_for("categories.showPage"))
    else:
        return render_template("errors/not_saved.html"), 400

@bp.post("/categories/deactivate/<int:id>")
def updateStatusDeactivate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        return render_template("errors/not_found.html"),404
    
    result=CategoryModel.updateStatus(category["id"], 0)

    if result:
        return redirect(url_for("categories.showPage", category=category))
    else:
        return render_template("errors/not_saved.html"), 400
    

@bp.post("/categories/activate/<int:id>")
def updateStatusActivate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        return render_template("errors/not_found.html"),404

    result=CategoryModel.updateStatus(category["id"], 1)
    
    if result:
        return redirect(url_for("categories.showPage", category=category))
    else:
        return render_template("errors/not_saved.html"), 400



