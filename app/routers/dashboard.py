from flask import Blueprint, redirect, render_template, session, url_for, request
from datetime import date
from app.models.AssetModel import *
from app.models.CategoryModel import *
from app.models.TransactionModel import *
from app.models.LogModel import *
from app.models.SiteModel import *
from app.models.LocationModel import *
from urllib.parse import urlparse

bd=Blueprint("dashboard", __name__)

sites=SiteModel.getActive()

@bd.route("/dashboard")
def showPage():
    if "user_id" not in session:
        return redirect(url_for("auth.showForm"))

    sites=SiteModel.getActive()
    current_site_id=session.get("site_id")

    site_id=session.get("site_id")
    summary=AssetModel.getSummary(site_id)

    categories=CategoryModel.getAllCategories(site_id)
    max_total = max([c["total_assets"] for c in categories], default=0) or 1

    total_assets=summary["total_assets"]
    functional_status=summary["functional"]
    damaged_assets=summary["damaged"]
    repair_status=summary["repair"]
    on_leave_status=summary["on_leave"]
    current_stock_assets=summary["current_stock"]
    out_stock=summary["out_stock"]
    min_stock_assets=summary["min_stock"]
    news=summary["news"]
    used=summary["used"]

    status={
        "operativo":functional_status,
        "dañado":damaged_assets,
        "en reparación":repair_status,
        "de baja":on_leave_status,
    }

    min_stock=AssetModel.getBelowMinStock(site_id)

    recent_assets=AssetModel.getRecent(site_id, 10)

    today=date.today().isoformat()
    transactions=TransactionModel.countTransactionsByDate(today)

    assets=AssetModel.getAll(site_id)
    locations=LocationModel.getAll(site_id)

    if session["user_role"] == "admin":
        return render_template("admin_dashboard.html",
                               total_assets=total_assets,
                               functional_status=functional_status,
                               damaged_assets=damaged_assets,
                               repair_status=repair_status,
                               on_leave_status=on_leave_status,
                               current_stock_assets=current_stock_assets, 
                               out_stock=out_stock,
                               min_stock_assets= min_stock_assets,
                               categories=categories,
                               max_total=max_total,
                               status=status,
                               min_stock=min_stock,
                               total_transactions=transactions, 
                               recent_assets=recent_assets, 
                               news=news,
                               used=used, 
                               sites=sites, 
                               current_site_id=current_site_id, 
                               username=session["user_name"]
                            )

    if session["user_role"] == "operador":
        return render_template("operative_dashboard.html",
                               total_assets=total_assets,
                               current_stock_assets=current_stock_assets,
                               min_stock_assets= min_stock_assets,
                               functional_status=functional_status,
                               damaged_assets=damaged_assets,
                               repair_status=repair_status,
                               on_leave_status=on_leave_status,
                               recent_assets=recent_assets,
                               min_stock=min_stock,
                               username=session["user_name"], 
                               total_transactions=transactions,
                               categories=categories,
                               status=status, 
                               assets=assets, 
                               locations=locations)
    
@bd.post("/sites/select")
def selectSite():
    site_id=request.form.get("site_id", type=int)
    active_ids=[site["id"] for site in SiteModel.getActive()]

    if site_id in active_ids:
        session["site_id"]=site_id
    else:
        session.pop("site_id", None)

    back=request.referrer
    if back and urlparse(back).netloc == request.host:
        return redirect(back)

    return redirect(url_for("dashboard.showPage"))
    
