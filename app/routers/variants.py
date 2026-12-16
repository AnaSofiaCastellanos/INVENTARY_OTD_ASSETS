from flask import Blueprint, redirect,render_template, request, url_for, session

from app.models.VariantsModel import *
from app.models.CategoryModel import *

categories=CategoryModel.getAllCategories()

bp=Blueprint("variants", __name__)

@bp.route("/variants")
def showPage():
    site_id=session.get("site_id")

    variants = VariantsModel.getAllVariants(site_id)
    return render_template("variants/index.html", variants=variants, categories=categories)

@bp.route("/variants/create")
def showForm():
    return render_template("variants/create.html")

@bp.route("/variants/update/<int:id>")
def showFormUpdate(id):
    variant = VariantsModel.getVariantById(id)
    return render_template("variants/update.html", variant=variant, categories=categories)

@bp.post("/variants/update/<int:id>")
def updateVariant(id):
    category_id = request.form.get("category_id", "").strip()
    name = request.form.get("name", "").strip()

    if not category_id or not name:
        return render_template("errors/missing_fields.html"), 400

    variant_model = VariantsModel(category_id, name)
    variant_id = variant_model.updateVariant(id, category_id, name)

    if variant_id:
        return redirect(url_for("variants.showPage"))
    else:
        return render_template("errors/variant_exists.html"), 409

@bp.post("/variants/deactivate/<int:id>")
def deactivateVariant(id):
    variant = VariantsModel.getVariantById(id)
    VariantsModel.updateStatus(variant["id"], 0)
    return redirect(url_for("variants.showPage", variant=variant))

@bp.post("/variants/activate/<int:id>")
def activateVariant(id):
    variant = VariantsModel.getVariantById(id)
    VariantsModel.updateStatus(variant["id"], 1)
    return redirect(url_for("variants.showPage", variant=variant))

@bp.post("/variants/create")
def createVariant():
    category_id = request.form.get("category_id", "").strip()
    name = request.form.get("name", "").strip()

    if not category_id or not name:
        return render_template("errors/missing_fields.html"), 400

    variant_model = VariantsModel(category_id, name)
    variant_id = variant_model.createVariant(category_id, name)

    if variant_id:
        return redirect(url_for("variants.showPage"))
    else:
        return render_template("errors/variant_exists.html"), 409