from flask import Blueprint,render_template
from app.models.AssetModel import *
from app.models.CategoryModel import *
from app.models.LocationModel import *
bp=Blueprint("assets", __name__)

categories=CategoryModel.getAllCategories()
locations=LocationModel.getAll()
status = {
    "operativo": "Operativo",
    "dañado": "Dañado",
    "en reparación": "En reparación",
    "de baja": "De baja"
}

@bp.route("/assets")
def showPage():
    assets=AssetModel.getActive()
    return render_template("assets/index.html",assets=assets, categories=categories, status=status)

@bp.route("/assets/create")
def showForm():
    return render_template("assets/create.html",categories=categories, status=status, locations=locations)

@bp.route("/assets/details/<int:id>")
def showAssetDetails(id:int):

    asset=AssetModel.getById(id)
    if not asset:
        return render_template("errors/not_found.html"),404
    
    computer_detail=None

    if(asset["category"])=="Torre":
        computer_detail=AssetModel.getComputerDetails(asset["id"])

    historial=AssetModel.getAssetHistorial(asset["id"])
    print(historial)
    transactions=AssetModel.getTransactions(asset["id"])
    print(transactions)
        
    return render_template("assets/details.html", asset=asset, computer_detail=computer_detail, historial=historial, transactions=transactions)
















































