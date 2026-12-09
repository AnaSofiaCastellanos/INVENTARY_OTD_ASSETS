from flask import Blueprint, redirect, render_template, session, url_for

bd=Blueprint("dashboard", __name__)

@bd.route("/dashboard")
def showForm():
    if "user_id" not in session:
        return redirect(url_for("auth.showForm"))

    if session["user_role"] == "admin":
        return render_template("admin_dashboard.html")

    if session["user_role"] == "operador":
        return render_template("operative_dashboard.html")
