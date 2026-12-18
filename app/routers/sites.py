from flask import Blueprint, render_template,session, request, url_for, redirect
from app.models.SiteModel import *
from app.models.LogModel import *

bp=Blueprint("sites", __name__)
log_model=LogModel()

@bp.route("/sites")
def showPage():
    sites = SiteModel.getActive()
    return render_template("sites/index.html", sites= sites, username=session["user_name"])

@bp.route("/sites/create")
def shoForm():
    return render_template("sites/create.html", username=session["user_name"])

@bp.route("/sites/update/<int:id>")
def showFormUpdate(id:int):
    site = SiteModel.getSiteById(id)

    if not site:
        log_model.create(session["user_id"],"Visualización","Acceso fallido al visualizar un site existente N° " + str(id) , "sites", "Formulario de actualización")
        return render_template("errors/not_found.html"), 404

    return render_template("sites/update.html", site=site, username=session["user_name"])

@bp.post("/sites/create")
def createSite():
    name= request.form.get("name", "").strip()
    address= request.form.get("address", "").strip()

    if not name or not address:
        log_model.create(session["user_id"], "Creación", "Intento fallido al crear un nuevo site", "sites", "Campos obligatorios incompletos") 
        return render_template("errors/missing_fields.hmtl"), 400

    site_exist=SiteModel.getSiteByName(name)

    if(site_exist):
        log_model.create(session["usesr_id"], "Creación", "Intento fallido al crear un nuevo site", "sites", "Ya se encuentra registrado")
        return render_template("errors/already_exist.hmtl"), 409

    site_id = SiteModel.createSite(name, address)

    if site_id:
        log_model.create(session["user_id"], "Creación", "Creación de el site N°" + str (site_id) + " exitosa", "categories")
        return redirect(url_for("sites.showPage"))
    else: 
        log_model.create(session["user_id"], "Creación", "Falla al crear un nuevo site", "sites", "Problema de la base de datos")
        return render_template("errors/not_saved.hmtl"), 400

@bp.post("/sites/update/<int:id>")
def updateSide(id:int):
    name = request.form.get("name", "").strip()
    address = request.form.get("adrress", "").strip()

    if not name : 
        log_model.create(session["user_id"], "Actualizacion", "Intento fallido al actualizar el site", "Sites", "Campos obligatorios")
        return render_template("errors/missing_fields.html"), 400

    site_exist= SiteModel.getSiteByName(name)

    if site_exist and site_exist["id"] != id:
        log_model.create(session["user_id"], "Actualizacion", "Intento fallido al actualizar el site", "Sites", "Ya se ecneuntra registrado")
        return render_template("errors/already_exist.html"), 409

    site = SiteModel.updateSite(id, name, address)

    if site:
        log_model.create(session["user_id"], "Actualizacion", "Actualizacion del site N°" + str(id) + "exitosa", "categories")
        return redirect(url_for("sites.showPage"))
    else:
        log_model.create(session["user_id"], "Actualizacion", "Falla al actualizar el site N°" + str(id) + "Problema de la base de datos", "categories")
        return render_template("errors/not_save.html"), 400
    

    