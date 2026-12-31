import sqlite3
from datetime import datetime
from app.db.db import connect

SELECT_TRANSACTIONS = (
    "SELECT t.id, datetime(t.created_at, 'localtime') AS created_at, t.type, t.quantity, t.notes,"
    " t.asset_id, a.name AS asset, a.serial, l.name AS location, s.name AS site, a.station AS station, a.brand, a.model, a.status, u.name AS user "
    " FROM transactions t"
    " INNER JOIN assets a ON a.id = t.asset_id"
    " INNER JOIN users u ON u.id = t.user_id"
    " INNER JOIN locations l ON l.id = a.location_id" 
    " INNER JOIN sites s ON s.id = a.site_id")

SELECT_STATUS_TRANSACTIONS = (
    "SELECT ah.id, datetime(ah.created_at, 'localtime') AS created_at, ah.type, ah.notes,"
    " ah.asset_id, a.name AS asset, a.serial, l.name AS location, s.name AS site, ah.station AS station, a.brand, a.model, ah.status, u.name AS user"
    " FROM asset_history ah"
    " INNER JOIN assets a ON a.id = ah.asset_id"
    " INNER JOIN users u ON u.id = ah.user_id"
    " INNER JOIN locations l ON l.id = ah.location_id"
    " LEFT JOIN sites s ON s.id = a.site_id")

PERIODS = {
    "day":   ("%Y-%m-%d", "-30 days"),
    "month": ("%Y-%m",    "-12 months"),
    "year":  ("%Y",       "-10 years"),
}

class TransactionModel:
    def __init__(self, asset_id:int, user_id:int, type:str, quantity:int, notes:str):
        self.asset_id:int=asset_id,
        self.user_id:int=user_id,
        self.type:str=type,        
        self.quantity:int=quantity,
        self.notes:str=notes

    @staticmethod
    def registerMovement(asset_id:int, user_id:int, control:str, type:str, quantity:int, location_id:int, status:str, type_movement:str, station:str=None, notes:str=None ):
        conn=connect()
        try:
            change = 0
            if type == "entrada":
                change = quantity
            elif type == "salida":
                change = -quantity

            if control == "unidad":
                conn.execute("UPDATE assets SET current_stock = current_stock + ?, location_id = ?, station = ?, status = ? WHERE id = ?",
                (change, location_id, station, status, asset_id))
                conn.execute("INSERT INTO asset_history (asset_id, user_id, location_id, status, station, notes, type)"
                    " VALUES (?,?,?,?,?,?,?)",
                    (asset_id, user_id, location_id, status, station, notes, type_movement))
            else:
                conn.execute("UPDATE assets SET current_stock = current_stock + ?, status = ? WHERE id = ?",
                (change, status, asset_id))

            if change != 0:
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
    def createStatusTransaction(asset_id:int, user_id:int, location_id:int, new_status:str, type:str, notes:str=None, station:str=None, stock_change:int=0):
        conn=connect()
        try:
            conn.execute("UPDATE assets SET status = ?, location_id = ?, station = ?, current_stock = current_stock + ? WHERE id = ?",
                (new_status, location_id, station, stock_change, asset_id))
            conn.execute("INSERT INTO asset_history (asset_id, user_id, location_id, status, notes, station, type)"
                " VALUES (?,?,?,?,?,?,?)",
                (asset_id, user_id, location_id, new_status, notes, station, type))

            if stock_change > 0:
                conn.execute("INSERT INTO transactions (asset_id, user_id, type, quantity, notes)"
                    " VALUES (?,?,?,?,?)",
                    (asset_id, user_id, "entrada", stock_change, notes))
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
            row=conn.execute("SELECT COUNT(id) AS total_transactions FROM asset_history WHERE date(created_at, 'localtime') = ?", (date,)).fetchone()
            conn.commit()
            return row["total_transactions"]
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()
            
    @staticmethod
    def getAll(site_id=None, date_from=None, date_to=None):
        conn=connect()
        try:
            transactions=conn.execute(
                SELECT_TRANSACTIONS + " WHERE (? IS NULL OR a.site_id = ?)"
                " AND (? IS NULL OR date(t.created_at, 'localtime') >= ?)"
                " AND (? IS NULL OR date(t.created_at, 'localtime') <= ?)"
                " ORDER BY t.created_at DESC, t.id DESC",
                (site_id, site_id, date_from, date_from, date_to, date_to))
            return transactions.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getAllStatus(site_id=None):
        conn=connect()
        try:
            transactions=conn.execute(
                SELECT_STATUS_TRANSACTIONS + " WHERE (? IS NULL OR a.site_id = ?) AND ah.type='estado' "
                " ORDER BY ah.created_at DESC, ah.id DESC", (site_id, site_id))
            transactions=conn.execute(
                SELECT_STATUS_TRANSACTIONS + " WHERE (? IS NULL OR a.site_id = ?) AND ah.type='estado' "
                " ORDER BY ah.created_at DESC, ah.id DESC", (site_id, site_id))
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
    def getStatusById(id:int):
        conn=connect()
        try:
            transaction=conn.execute(SELECT_STATUS_TRANSACTIONS + " WHERE ah.id = ?", (id,))
            return transaction.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getHistory(site_id=None, date_from=None, date_to=None):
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
                " AND (? IS NULL OR date(h.created_at, 'localtime') >= ?)"
                " AND (? IS NULL OR date(h.created_at, 'localtime') <= ?)"
                " ORDER BY h.created_at DESC, h.id DESC",
                (site_id, site_id, date_from, date_from, date_to, date_to))
            return historial.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getAssetHistoryByDay(site_id=None):
        conn=connect()
        try:
            row=conn.execute(
                "SELECT date(h.created_at, 'localtime') AS day, COUNT(*) AS total_movements " 
                " FROM asset_history h" 
                " INNER JOIN assets a ON a.id = h.asset_id " 
                " WHERE date(h.created_at, 'localtime') >= date('now', 'localtime', '-30 days')"
                " AND (? IS NULL OR a.site_id = ?)"
                " GROUP BY day ORDER BY day ASC",
            (site_id, site_id))

            return row.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getTransactionsByDay(site_id=None):
        conn=connect()
        try:
            row=conn.execute(
                "SELECT date(t.created_at, 'localtime') AS day, COUNT(*) AS total_movements " 
                " FROM transactions t" 
                " INNER JOIN assets a ON a.id = t.asset_id " 
                " WHERE date(t.created_at, 'localtime') >= date('now', 'localtime', '-30 days')"
                " AND (? IS NULL OR a.site_id = ?)"
                " GROUP BY day ORDER BY day ASC",
            (site_id, site_id))

            return row.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getTopMovedAssets(site_id=None, limit:int=10):
        conn=connect()
        try:
            rows=conn.execute(
                "SELECT a.id, a.name,"
                " COALESCE(SUM(CASE WHEN t.type = 'entrada' THEN t.quantity ELSE 0 END), 0) AS entries,"
                " COALESCE(SUM(CASE WHEN t.type = 'salida' THEN t.quantity ELSE 0 END), 0) AS exits"
                " FROM transactions t"
                " INNER JOIN assets a ON a.id = t.asset_id"
                " WHERE t.type IN ('entrada', 'salida')"
                " AND (? IS NULL OR a.site_id = ?)"
                " GROUP BY a.id ORDER BY (entries + exits) DESC, a.name ASC LIMIT ?", (site_id, site_id, limit))
            return rows.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getAssetHistoryByPeriod(period:str="day", site_id=None):
        date_format, since = PERIODS.get(period, PERIODS["day"])
        conn=connect()
        try:
            rows=conn.execute(
                "SELECT strftime(?, h.created_at, 'localtime') AS period, COUNT(*) AS total_movements"
                " FROM asset_history h"
                " INNER JOIN assets a ON a.id = h.asset_id"
                " WHERE date(h.created_at, 'localtime') >= date('now', 'localtime', ?)"
                " AND (? IS NULL OR a.site_id = ?)"
                " GROUP BY period ORDER BY period ASC",
                (date_format, since, site_id, site_id))
            return rows.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getTransactionsByPeriod(period:str="day", site_id=None):
        date_format, since = PERIODS.get(period, PERIODS["day"])
        conn=connect()
        try:
            rows=conn.execute(
                "SELECT strftime(?, t.created_at, 'localtime') AS period, COUNT(*) AS total_movements"
                " FROM transactions t"
                " INNER JOIN assets a ON a.id = t.asset_id"
                " WHERE date(t.created_at, 'localtime') >= date('now', 'localtime', ?)"
                " AND (? IS NULL OR a.site_id = ?)"
                " GROUP BY period ORDER BY period ASC",
                (date_format, since, site_id, site_id))
            return rows.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()