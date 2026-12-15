import sqlite3
from datetime import datetime
from app.db.db import connect

class TransactionModel:
    def __init__(self, asset_id:int, user_id:int, type:str, quantity:int, supplier_id:int, notes:str):
        self.asset_id:int=asset_id,
        self.user_id:int=user_id,
        self.type:str=type,        
        self.quantity:int=quantity,
        self.supplier_id:int=supplier_id,
        self.notes:str=notes

    @staticmethod
    def countTransactionByAsset(id:int):
        conn=connect()
        try:
            row=conn.execute("SELECT COUNT(id) AS total_transactions FROM transactions WHERE asset_id=?", (id,)).fetchone()
            conn.commit()

            return row["total_transactions"]
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def countTransactionsByUser(id:int):
        conn=connect()
        try:
            row=conn.execute("SELECT COUNT(id) AS total_transactions FROM transactions WHERE user_id=?",(id,)).fetchone()
            conn.commit()
            return row["total_transactions"]
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def countTransactionsByDate(date:datetime):
        conn=connect()
        try:
            row=conn.execute("SELECT COUNT(id) AS total_transactions FROM transactions WHERE created_at=?",(date,)).fetchone()
            conn.commit()
            return row["total_transactions"]
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()
        