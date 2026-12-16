import sqlite3
from app.db.db import connect
from datetime import datetime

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
    def updateStatus(id:int, active:int):
        conn = connect()
        try:
            conn.execute("UPDATE users SET active = ? WHERE id = ?", (active, id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("inactiveUser:", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateRole(id:int, role:str):
        conn = connect()
        try:
            conn.execute("UPDATE users SET role = ? WHERE id = ?", (role, id))
            conn.commit()
            return True
        except sqlite3.Error:
            return False
        finally:
            conn.close()

    @staticmethod
    def getAllUsers():
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, name, email, role, active, created_at 
                FROM users
            """)
            users = cursor.fetchall()

            users = [
                {
                    **dict(user),
                    "created_at": datetime.strptime(
                        user["created_at"], "%Y-%m-%d %H:%M:%S"
                    )
                }
                for user in users
            ]

            cursor.close()

        except Exception as e:
            print(f"Description error: {e}")
            return []

        finally:
            conn.close()

        return users

    @staticmethod
    def getUserByEmail(email: str):
        conn = connect()
        try:
            row = conn.execute(
                "SELECT id, name, email, role, password_hash, active, created_at, access_attempts"
                " FROM users WHERE email = ? LIMIT 1",
                (email,))
            return row.fetchone()
        except sqlite3.Error as error:
            print("getUserByEmail:", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def getUserById(id:int):
        conn = connect()
        try:
            row = conn.execute(
                "SELECT id, name, email, role, password_hash, active, created_at"
                " FROM users WHERE id = ? LIMIT 1",
                (id,))
            return row.fetchone()
        except sqlite3.Error as error:
            print("getUserById:", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def getUserByRole(role:str):
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, email, role, active, access_attempts FROM users WHERE role = ?", (role,))
            users = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return []
        finally:
            conn.close()
        return users

