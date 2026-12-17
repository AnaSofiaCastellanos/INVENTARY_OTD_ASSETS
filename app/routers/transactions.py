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

@bp.route("/transactions")
def showPage():
    site_id=session.get("site_id")

    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)
    transactions=TransactionModel.getAll(site_id)
    historial=TransactionModel.getHistory(site_id)

    return render_template("transactions/index.html", username=session["user_name"], assets=assets, locations=locations, transactions=transactions, historial=historial)

@bp.route("/transactions/details/<int:id>")
def showDetails():
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)
    return render_template("transactions/details.html", username=session["user_name"], assets=assets, locations=locations)

@bp.route("/transactions/create")
def showCreateForm():
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    return render_template("transactions/create.html", username=session["user_name"], assets=assets, locations=locations, status=status)

@bp.post("/transactions/create")
def createTransaction():
    asset_id=request.form.get("asset_id",type=int)
    quantity=request.form.get("quantity", type=int)
    location_id=request.form.get("location_id", type=int)
    notes=request.form.get("notes","") or None
    station=request.form.get("station", "") or None


    if not asset_id or not quantity or not location_id: 
        log_model.create(session["user_id"],"Creación","Intento fallido al registrar una transacción", "transactions", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    asset=AssetModel.getById(asset_id)
    if not asset:
        return render_template("errors/not_found.html"),404
    
    if asset["current_stock"==0]:
        return render_template("errors/insufficient_stock.html"),404

    stock=asset["current_stock"]-quantity
    type = "entrada" if location_id==1 else "salida"
   
    transaction_id=TransactionModel.createTransaction(asset["id"],session["user_id"], type, quantity, notes)

    if transaction_id:
        result_update_asset=AssetModel.updateAssetTransaction(asset["id"], stock, location_id, station)
        if result_update_asset:
            return redirect(url_for("transactions.showPage"))
        else:
            log_model.create(session["user_id"],"Creación","Falla al registrar una transacción ", "transactions", "Problema de la base de datos")
            return render_template("errors/not_saved.html"), 400
    else: 
        log_model.create(session["user_id"],"Creación","Falla al registrar una transacción ", "transactions", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400



    


