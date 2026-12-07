from sqlite3 import connect
from app.db.db import connect

class AuthModel:
    def __init__(self, email: str, password: str):
        self.email: str = email
        self.password: str = password

