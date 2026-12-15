from flask import Blueprint,render_template

bp=Blueprint("logs",__name__)

@bp.route("/logs")
def showPage():
    return render_template("logs/index.html")
