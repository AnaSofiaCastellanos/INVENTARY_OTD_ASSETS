from flask import Blueprint, render_template, request

from app.models.SuplierModel import *

bp=Blueprint("suppliers",__name__)

@bp.route("/suppliers")
def showPage():
    suppliers = SupplierModel.getAllSuppliers()
    return render_template("suppliers/index.html", suppliers=suppliers)

@bp.route("/suppliers/create")
def showForm():
    return render_template("suppliers/create.html")