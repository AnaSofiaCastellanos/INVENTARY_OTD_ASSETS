import sqlite3
from app.db.db import connect

class SiteModel:
    def __init__(self,id:int, name:str, address:str ):
        self.id=id,
        self.name=name,
        self.address=address

    @staticmethod
    def getActive():
        conn=connect()
        try:
            sites=conn.execute("SELECT id, name, address, active FROM sites WHERE active = 1 ORDER BY name ASC")
            return sites.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()
        