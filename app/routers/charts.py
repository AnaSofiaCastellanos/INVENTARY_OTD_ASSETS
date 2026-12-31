from flask import Blueprint, render_template, session
from app.models.CategoryModel import *
from app.models.AssetModel import *
from app.models.LocationModel import *
from app.models.TransactionModel import *
from app.models.SiteModel import *

bp=Blueprint("charts", __name__)

@bp.route("/charts")
def showPage():
    site_id=session.get("site_id")

    categories=CategoryModel.getAllCategories(site_id)
    labels_categories=[c["name"] for c in categories]
    values_categories=[c["total_assets"] for c in categories]

    summary=AssetModel.getSummary(site_id)
    labels_status=["Operativos", "Dañados", "En reparación", "De baja"]
    values_status=[summary["functional"],summary["damaged"],summary["repair"], summary["on_leave"]]

    locations=LocationModel.getAll(site_id)
    labels_locations=[l["name"] for l in locations]
    values_locations=[l["total_assets"] for l in locations]

    labels_condition=["Nuevos", "Usados"]
    values_condition=[summary["news"], summary["used"]]

    history=TransactionModel.getAssetHistoryByDay(site_id)
    history_by_day={h["day"]: h["total_movements"] for h in history}

    transactions=TransactionModel.getTransactionsByDay(site_id)
    transactions_by_day={t["day"]: t["total_movements"] for t in transactions}

    days=sorted(set(history_by_day) | set(transactions_by_day))

    values_history=[history_by_day.get(day, 0) for day in days]
    values_transactions=[transactions_by_day.get(day,0) for day in days]


    status_by_category=CategoryModel.getStatusByCategory(site_id)
    labels_status_by_category=[sc["name"] for sc in status_by_category]
    values_operative=[sc["operative"] for sc in status_by_category]
    values_damaged=[sc["damaged"] for sc in status_by_category]
    values_repair=[sc["repair"] for sc in status_by_category]
    values_on_leave=[sc["on_leave"] for sc in status_by_category]

    sites=SiteModel.getActive()
    labels_sites=[s["name"] for s in sites]
    values_sites=[s["total_assets"] for s in sites]

    top_assets=TransactionModel.getTopMovedAssets(site_id)
    labels_top_assets=[ta["name"] + " (N.º " + str(ta["id"]) + ")" for ta in top_assets]
    values_entries_top_assets=[ta["entries"] for ta in top_assets]
    values_exits_top_assets=[ta["exits"] for ta in top_assets]

    history_month=TransactionModel.getAssetHistoryByPeriod("month", site_id)
    labels_month=[row["period"] for row in history_month]
    values_history_month={hm["period"]: hm["total_movements"] for hm in history_month}

    history_year=TransactionModel.getAssetHistoryByPeriod("year", site_id)
    labels_year=[row["period"] for row in history_year]
    values_history_year={hm["period"]: hm["total_movements"] for hm in history_year}

    return render_template("charts/index.html", 
                           username=session["user_name"], 
                           labels_categories=labels_categories, 
                           values_categories=values_categories,

                           labels_status=labels_status, 
                           values_status=values_status, 

                           labels_locations=labels_locations, 
                           values_locations=values_locations, 

                           labels_condition=labels_condition, 
                           values_condition=values_condition, 

                            values_history=values_history, 
                            values_transactions=values_transactions, 
                            days=days, 

                            labels_status_by_category=labels_status_by_category, 
                            values_operative=values_operative,
                            values_damaged=values_damaged,
                            values_repair=values_repair,
                            values_on_leave=values_on_leave, 

                            labels_sites=labels_sites, 
                            values_sites=values_sites, 

                            labels_top_assets=labels_top_assets,
                            values_entries_top_assets=values_entries_top_assets,
                            values_exits_top_assets=values_exits_top_assets,

                            labels_month=labels_month,
                            values_history_month=values_history_month, 
                            labels_year=labels_year,
                            values_history_year=values_history_year
                           )