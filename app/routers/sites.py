from flask import Blueprint, render_template,session

bp=Blueprint("sites", __name__)

@bp.route("/sites")
def showPage():
    return render_template("sites/index.html", username=session["user_name"])