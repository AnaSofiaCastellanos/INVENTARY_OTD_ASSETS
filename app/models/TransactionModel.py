import sqlite3
from datetime import datetime
from app.db.db import connect

SELECT_TRANSACTIONS = (
    "SELECT t.id, datetime(t.created_at, 'localtime') AS created_at, t.type, t.quantity, t.notes,"
    " t.asset_id, a.name AS asset, a.serial, u.name AS user "
    " FROM transactions t"
    " INNER JOIN assets a ON a.id = t.asset_id"
    " INNER JOIN users u ON u.id = t.user_id" )

class TransactionModel:
    def __init__(self, asset_id:int, user_id:int, type:str, quantity:int, notes:str):
        self.asset_id:int=asset_id,
        self.user_id:int=user_id,
        self.type:str=type,        
        self.quantity:int=quantity,
        self.notes:str=notes

    @staticmethod
    def registerMovement(asset_id:int, user_id:int, control:str, type:str, quantity:int, location_id:int, status:str, station:str=None, notes:str=None):
        conn=connect()
        try:
            if control == "unidad":
                conn.execute("UPDATE assets SET location_id = ?, station = ? WHERE id = ?",
                    (location_id, station, asset_id))
                conn.execute("INSERT INTO asset_history (asset_id, user_id, location_id, status, station, notes)"
                    " VALUES (?,?,?,?,?,?)",
                    (asset_id, user_id, location_id, status, station, notes))
            else:
                change = quantity if type == "entrada" else -quantity
                conn.execute("UPDATE assets SET current_stock = current_stock + ? WHERE id = ?",
                    (change, asset_id))
                conn.execute("INSERT INTO transactions (asset_id, user_id, type, quantity, notes)"
                    " VALUES (?,?,?,?,?)",
                    (asset_id, user_id, type, quantity, notes))
            conn.commit()
            return True
        except sqlite3.Error as error:
            conn.rollback()
            print("Description error: ", error)
            return False
        finally:
            conn.close()
    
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
    @staticmethod
    def getAll(site_id=None):
        conn=connect()
        try:
            transactions=conn.execute(
                SELECT_TRANSACTIONS + " WHERE (? IS NULL OR a.site_id = ?)"
                " ORDER BY t.created_at DESC, t.id DESC", (site_id, site_id))
            return transactions.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getById(id:int):
        conn=connect()
        try:
            transaction=conn.execute(SELECT_TRANSACTIONS + " WHERE t.id = ?", (id,))
            return transaction.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getHistory(site_id=None):
        conn=connect()
        try:
            historial=conn.execute(
                "SELECT h.id, datetime(h.created_at, 'localtime') AS created_at, h.status, h.station, h.notes,"
                " h.asset_id, a.name AS asset, a.serial, l.name AS location, u.name AS user"
                " FROM asset_history h"
                " INNER JOIN assets a ON a.id = h.asset_id"
                " INNER JOIN locations l ON l.id = h.location_id"
                " INNER JOIN users u ON u.id = h.user_id"
                " WHERE (? IS NULL OR a.site_id = ?)"
                " ORDER BY h.created_at DESC, h.id DESC", (site_id, site_id))
            return historial.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()