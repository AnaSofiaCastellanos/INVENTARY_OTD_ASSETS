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
                "SELECT id, name, email, role, password_hash, active, access_attempts"
                " FROM users WHERE email = ? LIMIT 1",
                (email,))
            return row.fetchone()
        except sqlite3.Error as error:
            print("getUserByEmail:", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateAccessAttempts(id:int, attempts:int):
        conn = connect()
        try:
            conn.execute("UPDATE users SET access_attempts = ? WHERE id = ?", (attempts, id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("updateAccessAttempts:", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def inactiveUser(id:int):
        conn = connect()
        try:
            conn.execute("UPDATE users SET active = 0 WHERE id = ?", (id,))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("inactiveUser:", error)
            return False
        finally:
            conn.close()