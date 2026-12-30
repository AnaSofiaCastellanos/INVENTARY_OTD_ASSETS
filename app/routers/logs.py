from flask import Blueprint,render_template,session
from app.models.LogModel import *

bp=Blueprint("logs",__name__)
tables={
    "asset_history":"asset_history", 
    "assets":"assets", 
    "categories":"categories", 
    "computer_details":"computer_details", 
    "locations":"locations",
    "password_resets":"password_resets",
    "sities":"sities",  
    "suppliers":"suppliers",
    "transactions":"transactions",    
    "users":"users", 
    "variants":"variants", 
}

@bp.route("/logs")
def showPage():
    logs=LogModel.getAll(True)
    return render_template("logs/index.html", logs=logs, tables=tables, username=session["user_name"])
