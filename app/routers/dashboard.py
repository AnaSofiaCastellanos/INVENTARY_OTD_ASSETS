from flask import Blueprint, render_template, request

bd=Blueprint("dashboard", __name__)

@bd.route("/dashboard")
def showForm():
    return render_template("dashboard.html")