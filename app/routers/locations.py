from flask import Blueprint, render_template
from app.models.LocationModel import *
from app.models.AssetModel import *

bp=Blueprint("locations", __name__)

@bp.route("/locations")
def showPage():
    locations=LocationModel.getActive()
    return render_template("locations/index.html", locations=locations)

@bp.route("/locations/create")
def showForm():
    return render_template("locations/create.html")