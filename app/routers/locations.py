from flask import Blueprint, redirect, render_template, request, session
from app.models.LocationModel import *
from app.models.AssetModel import *
from app.models.LogModel import *

bp=Blueprint("locations", __name__)
log_model=LogModel()

floors={
    "7": "Piso 7",
    "8": "Piso 8"
}

@bp.route("/locations")
def showPage():
    site_id=session.get("site_id")
    locations=LocationModel.getAll(site_id)
    return render_template("locations/index.html", locations=locations, username=session["user_name"])

@bp.route("/locations/create")
def showForm():
    return render_template("locations/create.html", floors=floors, username=session["user_name"])

@bp.route("/locations/update/<int:id>")
def showFormUpdate(id):
    location=LocationModel.getById(id)

    if not location:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar una ubicación inexistente N° " + str(id), "locations", "Formulario de actualización")
        return render_template("errors/not_found.html"),404

    return render_template("locations/update.html", location=location, username=session["user_name"])

@bp.post("/locations/create")
def createLocation():
    name=request.form.get("name", "").strip()
    floor=request.form.get("floor","").strip()

    if not name or not floor:
        log_model.create(session["user_id"],"Creación","Intento fallido al crear una nueva ubicación", "locations", "Campos obligatorios incompletos")
        return render_template("errors/missing_fields.html"), 400

    location_exists=LocationModel.getByName(name)

    if location_exists:
        log_model.create(session["user_id"],"Creación","Intento fallido al crear una nueva ubicación", "locations", "Ya se encuentra registrada")
        return render_template("errors/location_exists.html"), 409

    location_id=LocationModel.createLocation(name, floor)

    if location_id:
        log_model.create(session["user_id"],"Creación","Creación de la ubicación N°" + str(location_id) + " exitosa", "locations")
        return redirect("/locations")
    else:
        log_model.create(session["user_id"],"Creación","Falla al crear una nueva ubicación", "locations", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400


@bp.post("/locations/update/<int:id>")
def updateLocation(id:int):
    location=LocationModel.getById(id)

    if not location:
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar una ubicación inexistente N° " + str(id), "locations")
        return render_template("errors/not_found.html"),404

    name=request.form.get("name", "").strip() or None
    floor=request.form.get("floor","").strip() or None

    location_exists=LocationModel.getByName(name)

    if location_exists:
        log_model.create(session["user_id"],"Actualización","Intento fallido al actualizar la ubicación N°" + str(id), "locations", "Ya se encuentra registrada")
        return render_template("errors/location_exists.html"), 409

    location_id=LocationModel.updateLocation(id, name,floor)

    if location_id:
        log_model.create(session["user_id"],"Actualización","Actualización de la ubicación N°" + str(id) + " exitosa", "locations")
        return redirect("/locations")
    else:
        log_model.create(session["user_id"],"Actualización","Falla al actualizar la ubicación N°" + str(id), "locations", "Problema de la base de datos")
        return render_template("errors/not_saved.html"), 400