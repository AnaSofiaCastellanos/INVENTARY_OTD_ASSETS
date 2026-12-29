import sqlite3
from app.db.db import connect

# LEFT JOIN: así también salen los registros que no tienen usuario (user_id vacío).
SELECT_LOGS = (
    "SELECT l.id, l.user_id, COALESCE(u.name, 'Desconocido') AS user,"
    " l.action, l.description, l.table_name, l.details,"
    " datetime(l.created_at, 'localtime') AS created_at"
    " FROM logs l"
    " LEFT JOIN users u ON u.id = l.user_id")


class LogModel:
    def __init__(self):
        self.id: int = 0
        self.id_user = None
        self.action: str = ""
        self.description: str = ""
        self.table: str = ""
        self.details = None

    # user_id puede ser None: cuando quien hizo la acción no es un usuario registrado.
    def create(self, user_id, action: str, description: str, table_name: str, details: str = None) -> int:
        conn = connect()
        try:
            row = conn.execute(
                "INSERT INTO logs (user_id, action, description, table_name, details)"
                " VALUES (?,?,?,?,?)",
                (user_id, action, description, table_name, details))
            conn.commit()

            self.id_user = user_id
            self.action = action
            self.description = description
            self.table = table_name
            self.details = details
            self.id = row.lastrowid

            return self.id
        except sqlite3.Error as error:
            print("LogModel.create:", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def getAll(limit:bool=False, date_from=None, date_to=None):
        conn = connect()
        try:
            query = (SELECT_LOGS +
                " WHERE (? IS NULL OR date(l.created_at, 'localtime') >= ?)"
                " AND (? IS NULL OR date(l.created_at, 'localtime') <= ?)"
                " ORDER BY l.id DESC")

            if limit:
                query += " LIMIT 10"

            rows = conn.execute(query, (date_from, date_from, date_to, date_to))
            return rows.fetchall()
        except sqlite3.Error as error:
            print("LogModel.getAll:", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getAllByAction(action: str):
        conn = connect()
        try:
            rows = conn.execute(SELECT_LOGS + " WHERE l.action = ? ORDER BY l.id DESC LIMIT 10", (action,))
            return rows.fetchall()
        except sqlite3.Error as error:
            print("LogModel.getAllByAction:", error)
            return []
        finally:
            conn.close()