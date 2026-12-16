from flask import Blueprint,render_template,request, redirect, session,url_for
from app.models.AssetModel import *
from app.models.CategoryModel import *
from app.models.LocationModel import *
from app.models.VariantsModel import *
from app.models.SiteModel import *

bp=Blueprint("assets", __name__)

categories=CategoryModel.getAllCategories()
sites=SiteModel.getActive()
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
    site_id=session.get("site_id")
    assets=AssetModel.getAll(site_id)

    return render_template("assets/index.html",sites=sites, assets=assets, categories=categories, status=status, conditions=conditions, locations=locations, username=session["user_name"])

@bp.route("/assets/create") 
def showForm():
    return render_template("assets/create.html",categories=categories, status=status, locations=locations, conditions=conditions,sites=sites, username=session["user_name"])

@bp.route("/assets/update/<int:id>")
def showUpdateForm(id:int):
    asset=AssetModel.getById(id)

    if not asset:
        return render_template("errors/not_found.html"),404
    
    return render_template("assets/update.html", asset=asset,categories=categories, variants=variants, status=status,locations=locations, conditions=conditions,sites=sites, username=session["user_name"])

@bp.post("/assets/create")
def createAsset():
    name=request.form.get("name", "").strip()
    category_id=request.form.get("category_id", type=int)
    status=request.form.get("status", "").strip()
    condition=request.form.get("condition", "").strip()
    location_id=request.form.get("location_id", type=int)
    site_id_create=request.form.get("site_id", type=int)
    unit=request.form.get("unit", "").strip()
    current_stock=request.form.get("current_stock", type=float)
    min_stock=request.form.get("min_stock", type=float)

    if not name or not category_id or not status or not condition or not location_id or not site_id_create or not unit or current_stock is None or min_stock is None:
        return render_template("errors/missing_fields.html"),400

    variant_id=request.form.get("variant_id", "").strip() or None
    serial=request.form.get("serial", "").strip() or None
    brand=request.form.get("brand", "").strip() or None
    model=request.form.get("model", "").strip() or None
    station=request.form.get("station", "").strip() or None
    notes=request.form.get("notes", "").strip() or None

    asset_id=AssetModel.createAsset(name, category_id, variant_id, serial, status, condition, brand, model, unit, current_stock, min_stock, location_id, site_id_create, station, notes)

    if not asset_id: 
        return render_template("errors/not_saved.html"),400


    if(request.form.get("has_computer_details")):
        processor=request.form.get("processor", "").strip()
        ram_gb=request.form.get("ram_gb", type=int)
        disk_type=request.form.get("disk_type", "")
        storage_gb=request.form.get("storage_gb", type=int)
        disk_serial=request.form.get("disk_serial", "").strip() or None

        if not processor or not ram_gb or not disk_type or not storage_gb:
            return render_template("errors/missing_fields.html"),400

        if not AssetModel.saveComputerDetails(id, processor, ram_gb, disk_type, storage_gb, disk_serial):
            return render_template("errors/not_saved.html"),400

    return redirect(url_for("assets.showAssetDetails", id=asset_id))

@bp.post("/assets/update/<int:id>")
def updateAsset(id:int):
    asset=AssetModel.getById(id)

    if not asset:
        return render_template("errors/not_found.html"),404

    name=request.form.get("name", "").strip()
    category_id=request.form.get("category_id", type=int)
    variant_id=request.form.get("variant_id", type=int)
    status=request.form.get("status", "")
    condition=request.form.get("condition", "")
    location_id=request.form.get("location_id", type=int)
    site_id_update=request.form.get("site_id", type=int)
    unit=request.form.get("unit", "").strip()
    current_stock=request.form.get("current_stock", type=float)
    min_stock=request.form.get("min_stock", type=float)

    # Opcionales: si llegan vacíos se guardan como None
    serial=request.form.get("serial", "").strip() or None
    brand=request.form.get("brand", "").strip() or None
    model=request.form.get("model", "").strip() or None
    notes=request.form.get("notes", "").strip() or None
    station=request.form.get("station", "").strip() or None

    if not name or not category_id or not status or not condition or not location_id or not site_id_update or not unit or current_stock is None or min_stock is None:
        return render_template("errors/missing_fields.html"),400

    result=AssetModel.updateAsset(id, category_id, variant_id, name, serial, brand, model, status, unit, current_stock, min_stock, location_id, notes, condition,station, site_id_update)

    if not result:
        return render_template("errors/not_saved.html"),400

    if request.form.get("has_computer_details"):
        processor=request.form.get("processor", "").strip()
        ram_gb=request.form.get("ram_gb", type=int)
        disk_type=request.form.get("disk_type", "")
        storage_gb=request.form.get("storage_gb", type=int)
        disk_serial=request.form.get("disk_serial", "").strip() or None

        if not processor or not ram_gb or not disk_type or not storage_gb:
            return render_template("errors/missing_fields.html"),400

        if not AssetModel.saveComputerDetails(id, processor, ram_gb, disk_type, storage_gb, disk_serial):
            return render_template("errors/not_saved.html"),400

    return redirect(url_for("assets.showAssetDetails", id=id))

@bp.post("/assets/activate/<int:id>")
def updateStatusActivate(id:int):
    asset=AssetModel.getById(id)

    if not asset: 
        return render_template("errors/not_found.html"),404

    assets=AssetModel.getAll()
    
    AssetModel.updateStatus(asset["id"], 1)

    return redirect(url_for("assets.showPage", assets=assets, categories=categories, status=status,conditions=conditions))

@bp.post("/assets/deactivate/<int:id>")
def updateStatusDeactivate(id:int):
    asset=AssetModel.getById(id)

    if not asset: 
        return render_template("errors/not_found.html"),404

    assets=AssetModel.getAll()
    
    AssetModel.updateStatus(asset["id"], 0)
    return redirect(url_for("assets.showPage", assets=assets, categories=categories, status=status,conditions=conditions))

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
      
    return render_template("assets/details.html", asset=asset, computer_detail=computer_detail, historial=historial, transactions=transactions, username=session["user_name"])

















































