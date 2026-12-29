from flask import Blueprint, render_template, session, current_app, request
from datetime import date
from app.models.AssetModel import *
from app.models.TransactionModel import *
from app.models.LogModel import *
import base64, os
from io import BytesIO
from flask import make_response
from xhtml2pdf import pisa

bp=Blueprint("reports", __name__)

def getLogo():
    with open(os.path.join(current_app.root_path, "static", "images", "logo.png"), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

def createPDF(html:str, filename:str):
    buffer=BytesIO()
    result=pisa.CreatePDF(html, dest=buffer)

    if result.err:
        return render_template("errors/not_saved.html"),500
    
    response=make_response(buffer.getvalue())
    response.headers["Content-Type"]="application/pdf"
    response.headers["Content-Disposition"]="attachment; filename=" + filename

    return response

def getDate(name:str):
    try:
        return date.fromisoformat(request.args.get(name, "")).isoformat()
    except ValueError:
        return None
    
@bp.route("/reports/assets")
def getAssetReport():
    if session.get("user_role") != "admin":
        return render_template("errors/403.html"), 403
    
    site_id=session.get("site_id")
    generated_at=date.today().isoformat()
    logo_src=getLogo()

    date_from=getDate("date_from")
    date_to=getDate("date_to")

    assets=AssetModel.getAll(site_id, date_from, date_to)

    template=render_template("reports/assets.html", assets=assets, username=session["user_name"], generated_at=generated_at, logo_src=logo_src, date_from=date_from, date_to=date_to)

    return createPDF(template, "reporte_activos_"+generated_at+".pdf")

@bp.route("/reports/transactions")
def getMovementReport():
    if session.get("user_role") != "admin":
        return render_template("errors/403.html"), 403
    
    site_id=session.get("site_id")
    generated_at=date.today().isoformat()
    logo_src=getLogo()

    date_from=getDate("date_from")
    date_to=getDate("date_to")

    transactions=TransactionModel.getAll(site_id, date_from, date_to)
    historial=TransactionModel.getHistory(site_id, date_from, date_to)

    template=render_template("reports/movements.html", transactions=transactions, historial=historial, username=session["user_name"], generated_at=generated_at, logo_src=logo_src, date_from=date_from, date_to=date_to)

    return createPDF(template, "reporte_movimientos_"+generated_at+".pdf")

@bp.route("/reports/logs")
def getLogsReport():
    if session.get("user_role") != "admin":
        return render_template("errors/403.html"), 403

    generated_at=date.today().isoformat()
    logo_src=getLogo()

    date_from=getDate("date_from")
    date_to=getDate("date_to")

    logs=LogModel.getAll(False, date_from, date_to)

    template=render_template("reports/activity.html", logs=logs, username=session["user_name"], generated_at=generated_at, logo_src=logo_src, date_from=date_from, date_to=date_to)

    return createPDF(template, "reporte_actividad_"+generated_at+".pdf")

    



