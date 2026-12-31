import os
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session,url_for
from app.routers import auth,assets,dashboard,categories,locations,users,suppliers,logs,transactions,variants,sites, reports, charts
from app.models.SiteModel import SiteModel
from app.models.LogModel import *
from app.models.UserModel import *
from datetime import timedelta
from flask_wtf.csrf import CSRFProtect

load_dotenv()

PUBLIC=["auth.showForm", "auth.login", "auth.showForgotPasswordPage", "auth.showRecoverySentPage", "auth.showResetPasswordPage" ,"static"]

OPERATOR_ENDPOINTS = {
    "assets.showOperative",
    "assets.showOperativeAssetDetails",

    "auth.logout",

    "dashboard.showPage",

    "dashboard.selectSite",

    "transactions.showOperative",
    "transactions.showDetailsOperative",
    "transactions.showCreateFormOperative",
    "transactions.createOperativeTransaction",
    "transactions.createStatusOperativeTransaction",
    "transactions.showStatusDetailsOperative"
}

ADMIN_ENDPOINTS={
    "assets.showPage", 
    "assets.showForm",
    "assets.showUpdateForm",
    "assets.showAssetDetails",
    "assets.createAsset",
    "assets.updateAsset",
    "assets.updateStatusActivate", 
    "assets.updateStatusDeactivate",

    "auth.logout",

    "categories.showPage",
    "categories.showForm",
    "categories.showFormUpdate",
    "categories.createCategory",
    "categories.updateCategory",
    "categories.updateStatusDeactivate",
    "categories.updateStatusActivate",

    "dashboard.showPage",
    "dashboard.selectSite",

    "locations.showPage",
    "locations.showForm",
    "locations.showFormUpdate",
    "locations.createLocation",
    "locations.updateLocation",

    "logs.showPage", 

    "reports.getLogo",
    "reports.createPDF",
    "reports.getDate",
    "reports.getAssetReport",
    "reports.getMovementReport",
    "reports.getLogsReport",

    "sites.showPage",
    "sites.shoForm",
    "sites.showFormUpdate",
    "sites.createSite",
    "sites.updateSide",

    "suppliers.showPage",
    "suppliers.showForm",
    "suppliers.showFormUpdate",
    "suppliers.createSupplier",
    "suppliers.deactivateSupplier",
    "suppliers.activateSupplier",
    "suppliers.updateSupplier",

    "transactions.showPage",
    "transactions.showDetails",
    "transactions.showCreateForm",
    "transactions.createTransaction",
    "transactions.createStatusTransaction",

    "users.showPage",
    "users.showForm",
    "users.createUser",
    "users.updateRoleAdmin",
    "users.updateRoleOperator",
    "users.updateStatusDeactivate",
    "users.updateStatusActivate",

    "variants.showPage", 
    "variants.showForm", 
    "variants.showFormUpdate", 
    "variants.updateVariant", 
    "variants.deactivateVariant",
    "variants.activateVariant",
    "variants.createVariant",

    "charts.showPage"
}

app= Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

CSRFProtect(app)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
)

#Routes Auth
app.register_blueprint(auth.bp)

#Routes Assets
app.register_blueprint(assets.bp)

#Routes Dashboard
app.register_blueprint(dashboard.bd)

#Routes Categories
app.register_blueprint(categories.bp)

#Routes Categories
app.register_blueprint(locations.bp)

#Routes Users
app.register_blueprint(users.bp)

#Routes Suppliers
app.register_blueprint(suppliers.bp)

#Routes Logs
app.register_blueprint(logs.bp)

#Routes Transactions
app.register_blueprint(transactions.bp)

#Routes Variants
app.register_blueprint(variants.bp)

#Routes Sites
app.register_blueprint(sites.bp)

#Routes Reports
app.register_blueprint(reports.bp)

#Routes Chars
app.register_blueprint(charts.bp)

@app.before_request
def requireLogin():
    if request.endpoint in PUBLIC or request.endpoint is None: 
        return None

    if "user_id" not in session:
        return redirect(url_for("auth.showForm"))

    user=UserModel.getUserById(session["user_id"])

    if not user or user["active"] == 0:
        session.clear()
        return redirect(url_for("auth.showForm"))

    session["user_role"]=user["role"]

    if session.get("user_role") != "admin" and request.endpoint not in OPERATOR_ENDPOINTS:
        log_model=LogModel()
        log_model.create(session["user_id"], "Acceso denegado", "Intento de entrar a " + request.path, "users", "Rol sin permiso")
        return render_template("errors/403.html"), 403

    if session.get("user_role") != "operador" and request.endpoint not in ADMIN_ENDPOINTS:
        log_model=LogModel()
        log_model.create(session["user_id"], "Acceso denegado", "Intento de entrar a " + request.path, "users", "Rol sin permiso")
        return render_template("errors/403.html"), 403

@app.after_request
def securityHeaders(response):
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "same-origin"
    if "user_id" in session:
        response.headers["Cache-Control"] = "no-store"
    return response

@app.errorhandler(404)
def notFound(error):
    return render_template("errors/404.html"), 404

@app.errorhandler(500)
def serverError(error):
    return render_template("errors/500.html"), 500

@app.context_processor
def siteContext():
    if "user_id" not in session:
        return {}
    return {"sites_menu": SiteModel.getActive(), "current_site_id": session.get("site_id")}


