import sqlite3
from app.db.db import connect

SELECT_LOCATIONS="SELECT id, name, status"

class LocationModel:
    def __init__(self,name:str):
        self.name:str=name

    @staticmethod
    def getAll():
        conn=connect()
        try:
            locations=conn.execute(SELECT_LOCATIONS +" FROM locations ORDER BY name ASC")
            conn.commit()
            return locations.fetchall()
        except sqlite3.IntegrityError as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getActive():
        conn=connect()
        try:
            locations=conn.execute(SELECT_LOCATIONS +" FROM locations WHERE status=1 ORDER BY name ASC")
            conn.commit()
            return locations.fetchall()
        except sqlite3.IntegrityError as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getById(id:int):
        conn=connect()
        try:
            location=conn.execute(SELECT_LOCATIONS + " FROM locations WHERE id=? AND status=1 ORDER BY name ASC",(id,))
            conn.commit()
            return location.fetchone()
        except sqlite3.IntegrityError as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getByName(name:str):
        conn=connect()
        try:
            location=conn.execute(SELECT_LOCATIONS + " FROM locations WHERE name=? AND status=1 ORDER BY name ASC", (name,))
            conn.commit()
            return location.fetchone()
        except sqlite3.IntegrityError as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

        

