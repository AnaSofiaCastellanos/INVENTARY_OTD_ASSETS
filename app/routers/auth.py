from flask import Blueprint, render_template, request

bp=Blueprint("auth",__name__)

@bp.route("/auth")
def showForm():
    return render_template("form_access/login.html")

@bp.post("/auth")
def login(): 
    if request.method=="POST":
        email=request.form("correo", "").strip()
        password=request.form("password", "")

        if not email or not password:
            return render_template("form_access/login.html")
        
        return render_template("dashboard.html")
    return render_template("form_access/login.html")



