import os
from dotenv import load_dotenv
from flask import Flask
from app.routers import auth,assets, register, dashboard

load_dotenv()

app= Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

#Routes Auth
app.register_blueprint(auth.bp)

#Routes Register
app.register_blueprint(register.bp)

#Routes Assets
app.register_blueprint(assets.bp)

#Routes Dashboard
app.register_blueprint(dashboard.bd)

