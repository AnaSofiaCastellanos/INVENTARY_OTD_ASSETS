import sqlite3
from app.db.db import connect

# Cada ubicación con el número de activos que tiene
SELECT_LOCATIONS = (
    "SELECT l.id, l.name, l.floor, l.active, COUNT(a.id) AS total_assets"
    " FROM locations l"
    " LEFT JOIN assets a ON a.location_id = l.id")

class LocationModel:
    def __init__(self,name:str):
        self.name:str=name

    @staticmethod
    def createLocation(name:str, floor:str)->int:
        conn=connect()
        try:
            row=conn.execute(
                "INSERT INTO locations (name, floor) VALUES(?,?)",
                (name,floor))
            conn.commit()

            return row.lastrowid
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    @staticmethod
    def updateLocation(id:int, name:str, floor:str)->int:
        conn=connect()
        try:
            row=conn.execute(
                "UPDATE locations SET name = ?, floor=? WHERE id = ?",
                (name, floor, id))
            conn.commit()
    
            return row.rowcount
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    @staticmethod
    def getAll():
        conn=connect()
        try:
            locations=conn.execute(SELECT_LOCATIONS + " GROUP BY l.id ORDER BY l.id ASC")
            return locations.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getActive():
        conn=connect()
        try:
            locations=conn.execute(SELECT_LOCATIONS + " WHERE l.active = 1 GROUP BY l.id ORDER BY l.name ASC")
            return locations.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getById(id:int):
        conn=connect()
        try:
            location=conn.execute(SELECT_LOCATIONS + " WHERE l.id = ? AND l.active = 1 GROUP BY l.id", (id,))
            return location.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getByName(name:str):
        conn=connect()
        try:
            location=conn.execute(SELECT_LOCATIONS + " WHERE l.name = ? AND l.active = 1 GROUP BY l.id", (name,))
            return location.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()