import sqlite3
from app.db.db import connect

class UserModel: 
    def __init__(self, name: str, email: str, password_hash: str, role: str):
        self.id:int=0
        self.name: str = name
        self.email: str = email
        self.password_hash: str = password_hash
        self.role: str = role

    def createUser(self)->int:
        conn=connect()
        try:
            row=conn.execute(
                "INSERT INTO users (name, email, password_hash, role) VALUES(?,?,?,?)", 
                (self.name, self.email, self.password_hash, self.role))
            conn.commit()

            self.id = row.lastrowid

            return self.id
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    @staticmethod
    def getUserByEmail(email: str):
        conn = connect()
        try:
            row = conn.execute(
                "SELECT id, name, email, role, password_hash FROM users WHERE email = ?", 
                (email,))
            return row.fetchone()
        except sqlite3.Error:
            return False
        finally:
            conn.close()























