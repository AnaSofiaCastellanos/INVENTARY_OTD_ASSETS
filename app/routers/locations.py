from flask import Blueprint, redirect, render_template, request, session
from app.models.LocationModel import *
from app.models.AssetModel import *

bp=Blueprint("locations", __name__)
floors={
    "7": "Piso 7", 
    "8": "Piso 8"
}

@bp.route("/locations")
def showPage():
    site_id=session.get("site_id")
    locations=LocationModel.getAll(site_id)
    return render_template("locations/index.html", locations=locations)

@bp.route("/locations/create")
def showForm():
    return render_template("locations/create.html", floors=floors)

@bp.route("/locations/update/<int:id>")
def showFormUpdate(id):
    location=LocationModel.getById(id)
    return render_template("locations/update.html", location=location)

@bp.post("/locations/create")
def createLocation():
    name=request.form.get("name", "").strip()
    floor=request.form.get("floor","").strip()

    if not name or not floor:
        return render_template("errors/missing_fields.html"), 400

    location_exists=LocationModel.getByName(name)

    if location_exists:
        return render_template("errors/location_exists.html"), 409

    location_id=LocationModel.createLocation(name, floor)

    if location_id:
        return redirect("/locations")
    else:
        return render_template("errors/not_saved.html"), 400


@bp.post("/locations/update/<int:id>")
def updateLocation(id:int):
    location=LocationModel.getById(id)

    if not location: 
        return render_template("errors/not_found.html"),404

    name=request.form.get("name", "").strip() or None
    floor=request.form.get("floor","").strip() or None

    location_exists=LocationModel.getByName(name)

    if location_exists:
        return render_template("errors/location_exists.html"), 409

    location_id=LocationModel.updateLocation(id, name,floor)

    if location_id:
        return redirect("/locations")
    else:
        return render_template("errors/not_saved.html"), 400