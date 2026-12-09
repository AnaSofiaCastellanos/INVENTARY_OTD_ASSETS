from flask import Blueprint,render_template
bp=Blueprint("assets", __name__)

@bp.route("/assets")
def showPage():
    return render_template("assets/index.html")

@bp.route("/assets/create")
def showForm():
    return render_template("assets/create.html")
















































