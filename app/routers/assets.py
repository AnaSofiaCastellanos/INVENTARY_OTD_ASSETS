from flask import Blueprint,render_template
from app.models.AssetModel import *
bp=Blueprint("assets", __name__)

@bp.route("/assets")
def showPage():
    assets=AssetModel.getAll()
    return render_template("assets/index.html",assets=assets)

@bp.route("/assets/create")
def showForm():
    return render_template("assets/create.html")















































