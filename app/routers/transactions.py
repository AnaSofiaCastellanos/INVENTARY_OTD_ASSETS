from flask import Blueprint,render_template

bp=Blueprint("transactions", __name__)

@bp.route("/transactions")
def showPage():
    return render_template("transactions/index.html")