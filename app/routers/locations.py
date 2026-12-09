from flask import Blueprint, render_template

bp=Blueprint("locations", __name__)

@bp.route("/locations")
def showPage():
    return render_template("locations/index.html")

@bp.route("/locations/create")
def showForm():
    return render_template("locations/create.html")