from flask import Blueprint, redirect, render_template, request, url_for

from app.models.SuplierModel import *

bp=Blueprint("suppliers",__name__)

@bp.route("/suppliers")
def showPage():
    suppliers = SupplierModel.getAllSuppliers()
    return render_template("suppliers/index.html", suppliers=suppliers)

@bp.route("/suppliers/create")
def showForm():
    return render_template("suppliers/create.html")

@bp.route("/suppliers/update/<int:id>")
def showFormUpdate(id:int):

    supplier = SupplierModel.getSupplierById(id)

    if not supplier:
        return render_template("errors/not_found.html"),404
    
    return render_template("suppliers/update.html", supplier=supplier)

@bp.post("/suppliers/create")
def createSupplier():
    name = request.form.get("name")
    phone = request.form.get("phone")
    email = request.form.get("email")

    SupplierModel.createSupplier(name, phone, email)
    return render_template("suppliers/create.html", success=True)

@bp.post("/suppliers/deactivate/<int:id>")
def deactivateSupplier(id:int):
    supplier = SupplierModel.getSupplierById(id)

    if not supplier:
        return render_template("errors/not_found.html"), 404

    result = SupplierModel.updateSupplierStatus(supplier ['id'], 0)

    if result:
        return redirect(url_for("suppliers.showPage", supplier=supplier))
    else:
        return render_template("errors/not_saved.html"), 400

@bp.post("/suppliers/activate/<int:id>")
def activateSupplier(id:int):
    supplier = SupplierModel.getSupplierById(id)

    if not supplier:
        return render_template("errors/not_found.html"), 404

    result = SupplierModel.updateSupplierStatus(supplier ['id'], 1)

    if result:
        return redirect(url_for("suppliers.showPage", supplier=supplier))
    else:
        return render_template("errors/not_saved.html"), 400

@bp.post("/suppliers/update/<int:id>")
def updateSupplier(id:int):
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    email = request.form.get("email" "").strip()

    if not name :
        return render_template("errors/missing_fields.html"), 400
    
    supplier_exist=SupplierModel.getSupplierByName(name)

    if(supplier_exist): 
        return render_template("errors/already_exists.html"), 409

    supplier= SupplierModel.updateSupplier(id, name, phone, email)

    if supplier:
        return redirect(url_for("suppliers.showPage"))
    else: return render_template("errors/not_saved.html"), 400
    



