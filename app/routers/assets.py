from flask import Blueprint,render_template
from app.models.AssetModel import *
from app.models.CategoryModel import *
from app.models.LocationModel import *
from app.models.VariantsModel import *
bp=Blueprint("assets", __name__)

categories=CategoryModel.getAllCategories()
locations=LocationModel.getAll()
variants=VariantsModel.getAllVariants()
status = {
    "operativo": "Operativo",
    "dañado": "Dañado",
    "en reparación": "En reparación",
    "de baja": "De baja"
}

conditions={
    "nuevo": "Nuevo",
    "usado": "Usado"
}

@bp.route("/assets")
def showPage():
    assets=AssetModel.getAll()
    return render_template("assets/index.html",assets=assets, categories=categories, status=status,conditions=conditions)

@bp.route("/assets/create")
def showForm():
    return render_template("assets/create.html",categories=categories, status=status, locations=locations)

@bp.route("/assets/update/<int:id>")
def showUpdateForm(id:int):
    asset=AssetModel.getById(id)

    if not asset:
        return render_template("errors/not_found.html"),404
    
    return render_template("assets/update.html", asset=asset,categories=categories, variants=variants, status=status,locations=locations, conditions=conditions)

@bp.route("/assets/details/<int:id>")
def showAssetDetails(id:int):

    asset=AssetModel.getById(id)
    if not asset:
        return render_template("errors/not_found.html"),404
    
    computer_detail=None

    if(asset["category"])=="Torre":
        computer_detail=AssetModel.getComputerDetails(asset["id"])

    historial=AssetModel.getAssetHistorial(asset["id"])
    transactions=AssetModel.getTransactions(asset["id"])
      
    return render_template("assets/details.html", asset=asset, computer_detail=computer_detail, historial=historial, transactions=transactions)
















































