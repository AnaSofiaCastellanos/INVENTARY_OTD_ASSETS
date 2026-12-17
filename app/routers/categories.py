from flask import Blueprint, redirect, render_template, request, session, url_for
from app.models.CategoryModel import *
from app.models.LogModel import *

bp=Blueprint("categories",__name__)
log_model=LogModel()

@bp.route("/categories")
def showPage():
    site_id=session.get("site_id")
    
    categories = CategoryModel.getAllCategories(site_id)
    return render_template("categories/index.html", categories=categories,username=session["user_name"])

@bp.route("/categories/create")
def showForm():
    return render_template("categories/create.html",username=session["user_name"])

@bp.route("/categories/update/<int:id>")
def showFormUpdate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar una categoría inexistente N° " + str(id) , "categories", "Formulario de actualización")
        return render_template("errors/not_found.html"),404
    
    return render_template("categories/update.html", category=category, username=session["user_name"])

@bp.post("/categories/create")
def createCategory():
    name = request.form.get("name", "").strip()
    control = request.form.get("control", "").strip()

    if not name or not control:
        log_model.create(session["user_id"],"Creación","Intento fallido al crear una nueva categoría", "categories", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    categoy_exists=CategoryModel.getCategoryName(name)

    if(categoy_exists):
        log_model.create(session["user_id"],"Creación","Intento fallido al crear una nueva categoría", "categories", "Ya se encuentra registrada")
        return render_template("errors/category_exists.html"), 409

    category_id = CategoryModel.createCategory(name, control)

    if category_id:
        log_model.create(session["user_id"],"Creación","Creación de la categoría N°"+ str(category_id) + " exitosa", "categories")
        return redirect(url_for("categories.showPage"))
    else:
        log_model.create(session["user_id"],"Creación","Falla al crear una nueva categoría", "categories", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/categories/update/<int:id>")
def updateCategory(id:int):
    name = request.form.get("name", "").strip()
    control = request.form.get("control", "").strip()

    if not name :
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar la categoría", "categories", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    categoy_exists=CategoryModel.getCategoryName(name)
    
    if categoy_exists and categoy_exists["id"] != id:
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar la categoría", "categories", "Ya se encuentra registrada")
        return render_template("errors/category_exists.html"), 409
    
    category= CategoryModel.updateCategory(id, name, control)

    if category:
        log_model.create(session["user_id"],"Actualización","Actualización de la categoría N°"+ str(id) + " exitosa", "categories")
        return redirect(url_for("categories.showPage"))
    else:
        log_model.create(session["user_id"],"Actualización","Falla al actualizar la categoría N°"+ str(id), "categories", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/categories/deactivate/<int:id>")
def updateStatusDeactivate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        log_model.create(session["user_id"],"Activación","Intento fallido al activar una categoría inexistente N° " + str(id) , "categories")
        return render_template("errors/not_found.html"),404
    
    result=CategoryModel.updateStatus(category["id"], 0)

    if result:
        log_model.create(session["user_id"],"Activación","Activación de la categoría N°"+ str(category["id"]) + " exitosa", "categories")
        return redirect(url_for("categories.showPage"))
    else:
        log_model.create(session["user_id"],"Activación","Falla al activar la categoría N°"+ str(category["id"]), "categories","Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400
    

@bp.post("/categories/activate/<int:id>")
def updateStatusActivate(id:int):
    category = CategoryModel.getCategoryById(id)

    if not category: 
        log_model.create(session["user_id"],"Inactivación","Intento fallido al inactivar una categoría inexistente N° " + str(id), "categories")
        return render_template("errors/not_found.html"),404

    result=CategoryModel.updateStatus(category["id"], 1)
    
    if result:
        log_model.create(session["user_id"],"Inactivación","Inactivación de la categoría N°"+ str(category["id"]) + " exitosa", "categories")
        return redirect(url_for("categories.showPage"))
    else:
        log_model.create(session["user_id"],"Inactivación","Falla al inactivar la categoría N°"+ str(category["id"]), "categories","Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400



