from flask import Blueprint, redirect, render_template, session, url_for
import datetime
from app.models.AssetModel import *
from app.models.CategoryModel import *
from app.models.TransactionModel import *
from app.models.LogModel import *

bd=Blueprint("dashboard", __name__)

now=datetime.now()

categories=CategoryModel.getCategoryByActive()
transactions=TransactionModel.countTransactionsByDate(now)
recent_assets=AssetModel.getRecent(10)

max_total = max([c["total_assets"] for c in categories], default=0) or 1

@bd.route("/dashboard")
def showPage():
    total_assets=AssetModel.countAssets(True)
    functional_status=AssetModel.countAssets(None,True)
    damaged_assets=AssetModel.countAssets(None, None,True)
    repair_status=AssetModel.countAssets(None,None,None,True)
    on_leave_status=AssetModel.countAssets(None,None, None,None,True)
    current_stock_assets=AssetModel.countAssets(None,None,None,None,None, True)
    out_stock=AssetModel.countAssets(None,None,None,None,None,None,True)
    min_stock_assets=AssetModel.countAssets(None,None,None,None,None,None,None,True)
    news=AssetModel.countAssets(None, None,None, None, None, None, None, None, None, True)
    used=AssetModel.countAssets(None, None,None, None, None, None, None, None, None, None, True)

    status={
        "operativo":functional_status,
        "dañado":damaged_assets,
        "en reparación":repair_status,
        "de baja":on_leave_status,
    }

    min_stock=AssetModel.getBelowMinStock()

    if "user_id" not in session:
        return redirect(url_for("auth.showForm"))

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
                               used=used
                            )

    if session["user_role"] == "operador":
        return render_template("operative_dashboard.html")
    
