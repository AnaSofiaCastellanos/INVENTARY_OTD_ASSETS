from flask import Blueprint,render_template

bp=Blueprint("variants", __name__)

@bp.route("/variants")
def showPage():
    return render_template("variants/index.html")

@bp.route("/variants/create")
def showForm():
    return render_template("variants/create.html")