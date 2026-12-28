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

    return render_template("transactions/index.html", username=session["user_name"], assets=assets, locations=locations, transactions=transactions, historial=historial, types=types, status=status)

@bp.route("/operative/transactions")
def showOperative():
    site_id=session.get("site_id")

    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)
    transactions=TransactionModel.getAll(site_id)
    historial=TransactionModel.getHistory(site_id)

    return render_template("transactions/index_operative.html", username=session["user_name"], assets=assets, locations=locations, transactions=transactions, historial=historial, types=types, status=status)

@bp.route("/transactions/details/<int:id>")
def showDetails(id:int):
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    transaction=TransactionModel.getById(id)

    if not transaction:
        return render_template("errors/not_found.html"),404
    
    return render_template("transactions/details.html", username=session["user_name"], assets=assets, locations=locations,transaction=transaction )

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
    notes=request.form.get("notes","") or None
    station=request.form.get("station", "") or None

    if not asset_id or not quantity or quantity <=0 or not location_id: 
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar una transacción", "transactions", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    asset=AssetModel.getById(asset_id)
    if not asset:
        return render_template("errors/not_found.html"),404

    movement_type = "entrada" if location_id==1 else "salida"

    if quantity >= asset["current_stock"]:
        return render_template("errors/insufficient_stock.html"),404

    if asset["control"] == "cantidad" and movement_type == "salida" and quantity > asset["current_stock"]:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Stock insuficiente")
        return render_template("errors/insufficient_stock.html"),400
   
    result=TransactionModel.registerMovement(asset["id"],session["user_id"], asset["control"], movement_type, quantity, location_id, asset["status"], station, notes)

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
        return render_template("errors/not_found.html"),404

    movement_type = "entrada" if location_id==1 else "salida"

    if quantity >= asset["current_stock"]:
        return render_template("errors/insufficient_stock.html"),404

    if asset["control"] == "cantidad" and movement_type == "salida" and quantity > asset["current_stock"]:
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Stock insuficiente")
        return render_template("errors/insufficient_stock.html"),400
   
    result=TransactionModel.registerMovement(asset["id"],session["user_id"], asset["control"], movement_type, quantity, location_id, asset["status"], station, notes)

    if not result:
        log_model.create(session["user_id"],"Creación","Falla al registrar un movimiento del activo N°" + str(asset["id"]), "transactions", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400

    log_model.create(session["user_id"],"Creación","Movimiento del activo N°" + str(asset["id"]) + " registrado", "transactions")
    return redirect(url_for("transactions.showOperative"))



    


