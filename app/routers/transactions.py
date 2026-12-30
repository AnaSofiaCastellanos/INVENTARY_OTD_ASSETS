from flask import Blueprint,render_template,session, request, redirect, url_for
from app.models.AssetModel import *
from app.models.LocationModel import *
from app.models.LogModel import *
from app.models.TransactionModel import * 

bp=Blueprint("transactions", __name__)
log_model=LogModel()

status = {
    "operativo": "Operativo",
    "dañado": "Dañado",
    "en reparación": "En reparación",
    "de baja": "De baja"
}

types={
    "entrada": "Entrada",
    "salida": "Salida",
    "ajuste": "Ajuste",
}

@bp.route("/transactions")
def showPage():
    site_id=session.get("site_id")

    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)
    transactions=TransactionModel.getAll(site_id)
    historial=TransactionModel.getHistory(site_id)
    status_transactions=TransactionModel.getAllStatus(site_id)

    return render_template("transactions/index.html", username=session["user_name"], assets=assets, locations=locations, transactions=transactions, historial=historial, types=types, status=status, status_transactions=status_transactions)

@bp.route("/operative/transactions")
def showOperative():
    site_id=session.get("site_id")

    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)
    transactions=TransactionModel.getAll(site_id)
    historial=TransactionModel.getHistory(site_id)
    status_transactions=TransactionModel.getAllStatus(site_id)

    return render_template("transactions/index_operative.html", username=session["user_name"], assets=assets, locations=locations, transactions=transactions, historial=historial, types=types, status=status, status_transactions=status_transactions)

@bp.route("/transactions/details/<int:id>")
def showDetails(id:int):
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    transaction=TransactionModel.getById(id)

    if not transaction:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar un movimiento inexistente N° " + str(id), "transactions")
        return render_template("errors/not_found.html"),404
    
    return render_template("transactions/details.html", username=session["user_name"], assets=assets, locations=locations,transaction=transaction )

@bp.route("/transactions/operative/details/<int:id>")
def showDetailsOperative(id:int):
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    transaction=TransactionModel.getById(id)

    if not transaction:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar un movimiento inexistente N° " + str(id), "transactions")
        return render_template("errors/not_found.html"),404
    
    return render_template("transactions/details_operative.html", username=session["user_name"], assets=assets, locations=locations,transaction=transaction )

@bp.route("/transactions/operative/status/details/<int:id>")
def showStatusDetailsOperative(id:int):
    status_transaction=TransactionModel.getStatusById(id)

    if not status_transaction:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar un cambio de estado inexistente N° " + str(id), "transactions")
        return render_template("errors/not_found.html"),404

    return render_template("transactions/status_details_operative.html", username=session["user_name"], status_transaction=status_transaction)

@bp.route("/transactions/create")
def showCreateForm():
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    return render_template("transactions/create.html", username=session["user_name"], assets=assets, locations=locations, status=status)

@bp.route("/transactions/operative/create")
def showCreateFormOperative():
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    return render_template("transactions/create_operative.html", username=session["user_name"], assets=assets, locations=locations, status=status)

@bp.post("/transactions/create")
def createTransaction():
    asset_id=request.form.get("asset_id",type=int)
    quantity=request.form.get("quantity", type=int)
    location_id=request.form.get("location_id", type=int)
    new_status=request.form.get("new_status", type=str)
    notes=request.form.get("notes","") or None
    station=request.form.get("station", "") or None

    if not asset_id or not quantity or quantity <=0 or not location_id: 
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar una transacción", "transactions", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    asset=AssetModel.getById(asset_id)
    if not asset:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento de un activo inexistente N° " + str(asset_id), "transactions")
        return render_template("errors/not_found.html"),404

    if new_status and new_status not in status:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Estado no permitido")
        return render_template("errors/invalid_value.html"),400


    if asset["control"] == "unidad" and location_id == asset["location_id"] and station == asset["station"]:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "El activo ya está en esa ubicación")
        return render_template("errors/same_location.html", location_name=asset["location"]), 400

    final_status = new_status or asset["status"]

    in_storage = asset["location_id"] == 1
    to_storage = location_id == 1

    if asset["control"] == "unidad" and in_storage == to_storage:
        movement_type = "traslado"
    else:
        movement_type = "entrada" if to_storage else "salida"

    if movement_type == "salida" and final_status != "operativo":
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Estado inválido: " + final_status)
        return render_template("errors/invalid_status.html", asset_status=final_status),400

    if movement_type == "salida" and quantity > asset["current_stock"]:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Stock insuficiente")
        return render_template("errors/insufficient_stock.html"),400

    result=TransactionModel.registerMovement(asset["id"],session["user_id"], asset["control"], movement_type, quantity, location_id, final_status, "stock y ubicación", station, notes)

    if not result:
        log_model.create(session["user_id"],"Creación","Falla al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

    log_model.create(session["user_id"],"Creación","Movimiento del activo N°" + str(asset["id"]) + " registrado", "transactions")
    return redirect(url_for("transactions.showPage"))

@bp.post("/transactions/operative/create")
def createOperativeTransaction():
    asset_id=request.form.get("asset_id",type=int)
    quantity=request.form.get("quantity", type=int)
    location_id=request.form.get("location_id", type=int)
    notes=request.form.get("notes","") or None
    station=request.form.get("station", "") or None

    if not asset_id or not quantity or quantity <=0 or not location_id: 
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar una transacción", "transactions", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    asset=AssetModel.getById(asset_id)
    if not asset:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento de un activo inexistente N° " + str(asset_id), "transactions")
        return render_template("errors/not_found.html"),404

    if asset["control"] == "unidad" and location_id == asset["location_id"] and station == asset["station"]:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "El activo ya está en esa ubicación")
        return render_template("errors/same_location.html", location_name=asset["location"]), 400
    
    if asset["control"] == "unidad":
        quantity = 1

    in_storage = asset["location_id"] == 1
    to_storage = location_id == 1

    if asset["control"] == "unidad" and in_storage == to_storage:
        movement_type = "traslado"
    else:
        movement_type = "entrada" if to_storage else "salida"

    if movement_type == "salida" and asset["status"] != "operativo":
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Estado inválido: " + asset["status"])
        return render_template("errors/invalid_status.html", asset_status=asset["status"]),400

    if movement_type == "salida" and quantity > asset["current_stock"]:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Stock insuficiente")
        return render_template("errors/insufficient_stock.html"),400

    result=TransactionModel.registerMovement(asset["id"],session["user_id"], asset["control"], movement_type, quantity, location_id, asset["status"], "stock y ubicación", station, notes)

    if not result:
        log_model.create(session["user_id"],"Creación","Falla al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

    log_model.create(session["user_id"],"Creación","Movimiento del activo N°" + str(asset["id"]) + " registrado", "transactions")
    return redirect(url_for("transactions.showOperative"))

@bp.post("/transactions/status")
def createStatusTransaction():
    asset_id = request.form.get("asset_id", type=int)
    new_status = request.form.get("status", type=str)

    notes =request.form.get("notes", "") or None
    notes =request.form.get("status_notes", "") or None


    if not asset_id or not new_status: 
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar una transacción de cambio de estado", "transactions", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    asset=AssetModel.getById(asset_id)
    if not asset:
        log_model.create(session["user_id"],"Creación","Intento fallido al cambiar el estado de un activo inexistente N° " + str(asset_id), "transactions")
        return render_template("errors/not_found.html"),404

    if new_status not in status:
        log_model.create(session["user_id"],"Creación","Intento fallido al cambiar el estado del activo N°" + str(asset["id"]), "transactions", "Estado no permitido")
        return render_template("errors/invalid_value.html"),400

    location_id = asset["location_id"]
    station = asset["station"]
    stock_change = 0

    if new_status != "operativo" and location_id != 1:
        location_id = 1
        station = None
        if asset["control"] == "unidad" and new_status != "de baja":
            stock_change = 1

    result=TransactionModel.createStatusTransaction(asset["id"], session["user_id"], location_id, new_status, "estado", notes, station, stock_change)

    if not result: 
        log_model.create(session["user_id"],"Creación","Falla al registrar el cambio de estado del activo N°" + str(asset["id"]), "transactions", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

    log_model.create(session["user_id"],"Creación","Cambio de estado del activo N°" + str(asset["id"]) + " a " + new_status + " registrado", "transactions")
    return redirect(url_for("transactions.showPage"))

@bp.post("/transactions/operative/status")
def createStatusOperativeTransaction():
    asset_id = request.form.get("asset_id", type=int)
    new_status = request.form.get("status", type=str)
    notes =request.form.get("notes", "") or None

    if not asset_id or not new_status: 
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar una transacción de cambio de estado", "transactions", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    asset=AssetModel.getById(asset_id)
    if not asset:
        log_model.create(session["user_id"],"Creación","Intento fallido al cambiar el estado de un activo inexistente N° " + str(asset_id), "transactions")
        return render_template("errors/not_found.html"),404

    if new_status not in status:
        log_model.create(session["user_id"],"Creación","Intento fallido al cambiar el estado del activo N°" + str(asset["id"]), "transactions", "Estado no permitido")
        return render_template("errors/invalid_value.html"),400


    location_id = asset["location_id"]
    station = asset["station"]
    stock_change = 0

    if new_status != "operativo" and location_id != 1:
        location_id = 1
        station = None
        if asset["control"] == "unidad" and new_status != "de baja":
            stock_change = 1

    result=TransactionModel.createStatusTransaction(asset["id"], session["user_id"], location_id, new_status, "estado", notes, station, stock_change)

    if not result: 
        log_model.create(session["user_id"],"Creación","Falla al registrar el cambio de estado del activo N°" + str(asset["id"]), "transactions", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

    log_model.create(session["user_id"],"Creación","Cambio de estado del activo N°" + str(asset["id"]) + " a " + new_status + " registrado", "transactions")
    return redirect(url_for("transactions.showOperative"))