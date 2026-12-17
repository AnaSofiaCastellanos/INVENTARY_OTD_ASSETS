from flask import Blueprint, redirect,render_template, request, url_for, session

from app.models.VariantsModel import *
from app.models.CategoryModel import *
from app.models.LogModel import *

categories=CategoryModel.getAllCategories()

bp=Blueprint("variants", __name__)
log_model=LogModel()

@bp.route("/variants")
def showPage():
    site_id=session.get("site_id")

    variants = VariantsModel.getAllVariants(site_id)
    return render_template("variants/index.html", variants=variants, categories=categories, username=session["user_name"])

@bp.route("/variants/create")
def showForm():
    return render_template("variants/create.html", categories=categories, username=session["user_name"])

@bp.route("/variants/update/<int:id>")
def showFormUpdate(id):
    variant = VariantsModel.getVariantById(id)

    if not variant:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar una variante inexistente N° " + str(id), "variants", "Formulario de actualización")
        return render_template("errors/not_found.html"),404

    return render_template("variants/update.html", variant=variant, categories=categories, username=session["user_name"])

@bp.post("/variants/update/<int:id>")
def updateVariant(id):
    category_id = request.form.get("category_id", "").strip()
    name = request.form.get("name", "").strip()

    if not category_id or not name:
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar la variante N°" + str(id), "variants", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    variant_model = VariantsModel(category_id, name)
    variant_id = variant_model.updateVariant(id, category_id, name)

    if variant_id:
        log_model.create(session["user_id"],"Actualización","Actualización de la variante N°" + str(id) + " exitosa", "variants")
        return redirect(url_for("variants.showPage"))
    else:
        log_model.create(session["user_id"],"Actualización","Falla al actualizar la variante N°" + str(id), "variants", "Ya se encuentra registrada")
        return render_template("errors/variant_exists.html"), 409

@bp.post("/variants/deactivate/<int:id>")
def deactivateVariant(id):
    variant = VariantsModel.getVariantById(id)

    if not variant:
        log_model.create(session["user_id"],"Inactivación","Intento fallido al inactivar una variante inexistente N° " + str(id), "variants")
        return render_template("errors/not_found.html"),404

    result=VariantsModel.updateStatus(variant["id"], 0)

    if result:
        log_model.create(session["user_id"],"Inactivación","Inactivación de la variante N°" + str(id) + " exitosa", "variants")
        return redirect(url_for("variants.showPage"))
    else:
        log_model.create(session["user_id"],"Inactivación","Falla al inactivar la variante N°" + str(id), "variants", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/variants/activate/<int:id>")
def activateVariant(id):
    variant = VariantsModel.getVariantById(id)

    if not variant:
        log_model.create(session["user_id"],"Activación","Intento fallido al activar una variante inexistente N° " + str(id), "variants")
        return render_template("errors/not_found.html"),404

    result=VariantsModel.updateStatus(variant["id"], 1)

    if result:
        log_model.create(session["user_id"],"Activación","Activación de la variante N°" + str(id) + " exitosa", "variants")
        return redirect(url_for("variants.showPage"))
    else:
        log_model.create(session["user_id"],"Activación","Falla al activar la variante N°" + str(id), "variants", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/variants/create")
def createVariant():
    category_id = request.form.get("category_id", "").strip()
    name = request.form.get("name", "").strip()

    if not category_id or not name:
        log_model.create(session["user_id"],"Creación","Intento fallido al crear una nueva variante", "variants", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    variant_model = VariantsModel(category_id, name)
    variant_id = variant_model.createVariant(category_id, name)

    if variant_id:
        log_model.create(session["user_id"],"Creación","Creación de la variante N°" + str(variant_id) + " exitosa", "variants")
        return redirect(url_for("variants.showPage"))
    else:
        log_model.create(session["user_id"],"Creación","Falla al crear una nueva variante", "variants", "Ya se encuentra registrada")
        return render_template("errors/variant_exists.html"), 409