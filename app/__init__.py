from flask import Flask
from app.routers import auth,assets

app= Flask(__name__)

app.register_blueprint(auth.bp)


