from flask import Blueprint, redirect, render_template, request, url_for,session

from app.models.SuplierModel import *
from app.models.LogModel import *

bp=Blueprint("suppliers",__name__)
log_model=LogModel()

@bp.route("/suppliers")
def showPage():
    suppliers = SupplierModel.getAllSuppliers()
    return render_template("suppliers/index.html", suppliers=suppliers, username=session["user_name"])

@bp.route("/suppliers/create")
def showForm():
    return render_template("suppliers/create.html", username=session["user_name"])

@bp.route("/suppliers/update/<int:id>")
def showFormUpdate(id:int):

    supplier = SupplierModel.getSupplierById(id)

    if not supplier:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar un proveedor inexistente N° " + str(id), "suppliers", "Formulario de actualización")
        return render_template("errors/not_found.html"),404

    return render_template("suppliers/update.html", supplier=supplier, username=session["user_name"])

@bp.post("/suppliers/create")
def createSupplier():
    name = request.form.get("name")
    phone = request.form.get("phone")
    email = request.form.get("email")

    supplier_id=SupplierModel.createSupplier(name, phone, email)

    if not supplier_id:
        log_model.create(session["user_id"],"Creación","Falla al crear un nuevo proveedor", "suppliers", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

    log_model.create(session["user_id"],"Creación","Creación del proveedor N°" + str(supplier_id) + " exitosa", "suppliers")
    return render_template("suppliers/create.html", success=True, username=session["user_name"])

@bp.post("/suppliers/deactivate/<int:id>")
def deactivateSupplier(id:int):
    supplier = SupplierModel.getSupplierById(id)

    if not supplier:
        log_model.create(session["user_id"],"Inactivación","Intento fallido al inactivar un proveedor inexistente N° " + str(id), "suppliers")
        return render_template("errors/not_found.html"), 404

    result = SupplierModel.updateSupplierStatus(supplier ['id'], 0)

    if result:
        log_model.create(session["user_id"],"Inactivación","Inactivación del proveedor N°" + str(id) + " exitosa", "suppliers")
        return redirect(url_for("suppliers.showPage", supplier=supplier))
    else:
        log_model.create(session["user_id"],"Inactivación","Falla al inactivar el proveedor N°" + str(id), "suppliers", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/suppliers/activate/<int:id>")
def activateSupplier(id:int):
    supplier = SupplierModel.getSupplierById(id)

    if not supplier:
        log_model.create(session["user_id"],"Activación","Intento fallido al activar un proveedor inexistente N° " + str(id), "suppliers")
        return render_template("errors/not_found.html"), 404

    result = SupplierModel.updateSupplierStatus(supplier ['id'], 1)

    if result:
        log_model.create(session["user_id"],"Activación","Activación del proveedor N°" + str(id) + " exitosa", "suppliers")
        return redirect(url_for("suppliers.showPage", supplier=supplier))
    else:
        log_model.create(session["user_id"],"Activación","Falla al activar el proveedor N°" + str(id), "suppliers", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

@bp.post("/suppliers/update/<int:id>")
def updateSupplier(id:int):
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    email = request.form.get("email", "").strip()

    if not name :
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar el proveedor N°" + str(id), "suppliers", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    supplier_exist=SupplierModel.getSupplierByName(name)

    if(supplier_exist):
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar el proveedor N°" + str(id), "suppliers", "Ya se encuentra registrado")
        return render_template("errors/already_exists.html"), 409

    supplier= SupplierModel.updateSupplier(id, name, phone, email)

    if supplier:
        log_model.create(session["user_id"],"Actualización","Actualización del proveedor N°" + str(id) + " exitosa", "suppliers")
        return redirect(url_for("suppliers.showPage"))
    else:
        log_model.create(session["user_id"],"Actualización","Falla al actualizar el proveedor N°" + str(id), "suppliers", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400