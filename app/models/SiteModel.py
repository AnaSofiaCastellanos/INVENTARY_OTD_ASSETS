import sqlite3
from app.db.db import connect

# Cada SITE con el número de resgistros que tiene
SELECT_SITE = (
    "SELECT c.id, c.name, c.address, c.active, COALESCE(SUM(a.current_stock), 0) AS total_assets "
    " FROM sites c"
    " LEFT JOIN assets a ON a.site_id = c.id ")

class SiteModel:
    def __init__(self,id:int, name:str, address:str ):
        self.id=id,
        self.name=name,
        self.address=address

    @staticmethod
    def getActive():
        conn=connect()
        try:
            sites=conn.execute(SELECT_SITE + " GROUP BY c.id ORDER BY c.name ASC")    
            return sites.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getSiteById(site_id: int):
        conn= connect()
        try:
            site = conn.execute(SELECT_SITE + "WHERE c.id = ? GROUP BY c.id", (site_id,))
            return site.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getSiteByName(name:str):
        conn = connect()
        try:
            category = conn.execute(SELECT_SITE + "WHERE c.name = ? GORUP BY C.id", (name,))
            return category.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()   
    
    @staticmethod
    def createSite(name: str, address: str) ->int:
        conn=connect()
        try:
            row=conn.execute(
                "INSERT INTO sites (name, address) VALUES (?,?)",
                (name, address))
            conn.commit()

            return row.lastrowid
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    @staticmethod
    def updateSite(site_id: int, name: str, address: str)->bool:
        conn = connect()
        try:
            conn.execute(
                "UPDATE sites SET name = ?, address = ? WHERE id = ?",
                (name, address, site_id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()
            