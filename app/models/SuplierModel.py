from dbm import sqlite3
from app.db.db import connect



class SupplierModel: 
    def __init__(self, name: str, phone: str, email: str, active: bool):
        self.name: str = name
        self.phone: str = phone
        self.email: str = email
        self.active: bool = active

    @staticmethod
    def getAllSuppliers():
        conn = connect()
        try:
            suppliers = conn.execute("SELECT * FROM suppliers ORDER BY id ASC")
            return suppliers.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getSupplierById(supplier_id: int):
        conn = connect()
        try:
            supplier = conn.execute("SELECT * FROM suppliers WHERE id = ?", (supplier_id,))
            return supplier.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getSupplierByName(name: str):   
        conn = connect()
        try:
            supplier = conn.execute("SELECT * FROM suppliers WHERE name = ?", (name,))
            return supplier.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def createSupplier(name: str, phone: str, email: str):
        conn = connect()
        try:
            conn.execute("INSERT INTO suppliers (name, phone, email) VALUES (?, ?, ?)", (name, phone, email))
            conn.commit()
        except sqlite3.Error as error:
            print("Description error: ", error)
        finally:
            conn.close()

    @staticmethod
    def updateSupplierStatus(supplier_id: int, active: bool):
        conn = connect()
        try:
            conn.execute("UPDATE suppliers SET active = ? WHERE id = ?", (active, supplier_id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
        finally:
            conn.close()

    @staticmethod
    def updateSupplier(supplier_id: int, name:str, phone: str, email: str):
        conn = connect()
        try: 
            conn.execute(
                "UPDATE suppliers SET name = ?, phone = ?, email = ? WHERE id = ?",
                (name, phone, email, supplier_id)
            )
            conn.commit()
            return True
        except sqlite3.error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()
