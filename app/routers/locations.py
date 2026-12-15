from flask import Blueprint, redirect, render_template, request
from app.models.LocationModel import *
from app.models.AssetModel import *

bp=Blueprint("locations", __name__)

@bp.route("/locations")
def showPage():
    locations=LocationModel.getAll()
    return render_template("locations/index.html", locations=locations)

@bp.route("/locations/create")
def showForm():
    return render_template("locations/create.html")

@bp.route("/locations/update/<int:id>")
def showFormUpdate(id):
    location=LocationModel.getById(id)
    return render_template("locations/update.html", location=location)

@bp.post("/locations/create")
def createLocation():
    name=request.form.get("name", "").strip()

    if not name:
        return render_template("errors/missing_fields.html"), 400

    location_model=LocationModel(name)
    location_id=location_model.createLocation(name)

    if location_id:
        return redirect("/locations")
    else:
        return render_template("errors/location_exists.html"), 409


@bp.post("/locations/update/<int:id>")
def updateLocation(id):
    name=request.form.get("name", "").strip()

    if not name:
        return render_template("errors/missing_fields.html"), 400

    location_model=LocationModel(name)
    location_id=location_model.updateLocation(id, name)

    if location_id:
        return redirect("/locations")
    else:
        return render_template("errors/location_exists.html"), 409