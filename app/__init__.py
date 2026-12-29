import os
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session,url_for
from app.routers import auth,assets,dashboard,categories,locations,users,suppliers,logs,transactions,variants,sites, reports
from app.models.SiteModel import SiteModel

load_dotenv()

PUBLIC=["auth.showForm", "auth.login", "auth.showForgotPasswordPage", "auth.showRecoverySentPage", "auth.showResetPasswordPage" ,"static"]

app= Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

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

@app.before_request
def requireLogin():
    if request.endpoint in PUBLIC or request.endpoint is None: 
        return None

    if "user_id" not in session:
        return redirect(url_for("auth.showForm"))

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


