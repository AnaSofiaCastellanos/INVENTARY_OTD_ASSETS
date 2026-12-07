from flask import Flask
from app.routers import auth,assets, register, dashboard

app= Flask(__name__)

#Routes Auth
app.register_blueprint(auth.bp)

#Routes Register
app.register_blueprint(register.bp)

#Routes Assets
app.register_blueprint(assets.bp)

#Routes Dashboard
app.register_blueprint(dashboard.bd)

