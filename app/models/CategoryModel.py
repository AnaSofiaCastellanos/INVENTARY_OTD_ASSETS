import sqlite3
from app.db.db import connect

# Cada categoría con el número de activos que tiene
SELECT_CATEGORY = (
    "SELECT c.id, c.name, c.control, c.active, COALESCE(SUM(a.current_stock), 0) AS total_assets"
    " FROM categories c"
    " LEFT JOIN assets a ON a.category_id = c.id")

SELECT_CATEGORY_SITE = (
    "SELECT c.id, c.name, c.control, c.active, COALESCE(SUM(a.current_stock), 0) AS total_assets"
    " FROM categories c"
    " LEFT JOIN assets a ON a.category_id = c.id"
    " AND (? IS NULL OR a.site_id=?)")

class CategoryModel:
    def __init__(self, name:str, control:str):
        self.name:str=name
        self.control:str=control
    

    @staticmethod
    def createCategory(name:str, control:str)->int:
        conn=connect()
        try:
            row=conn.execute(
                "INSERT INTO categories (name, control) VALUES(?,?)",
                (name, control))
            conn.commit()

            return row.lastrowid
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    @staticmethod
    def updateStatus(category_id:int, status:int)->bool:
        conn = connect()
        try:
            conn.execute(
                "UPDATE categories SET active = ? WHERE id = ?",
                (status, category_id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def updateCategory(category_id:int, name:str, control:str)->bool:
        conn = connect()
        try:
            conn.execute(
                "UPDATE categories SET name = ?, control = ? WHERE id = ?",
                (name, control, category_id))
            conn.commit()
            return True
        except sqlite3.Error as error:
            print("Description error: ", error)
            return False
        finally:
            conn.close()

    @staticmethod
    def getAllCategories(site_id=None):
        conn = connect()
        try:
            categories = conn.execute(SELECT_CATEGORY_SITE + " GROUP BY c.id ORDER BY c.id ASC",  (site_id, site_id))
            return categories.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getCategoryById(category_id:int):
        conn = connect()
        try:
            category = conn.execute(SELECT_CATEGORY + " WHERE c.id = ? GROUP BY c.id", (category_id,))
            return category.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getCategoryName(name:str):
        conn = connect()
        try:
            category = conn.execute(SELECT_CATEGORY + " WHERE c.name = ? GROUP BY c.id", (name,))
            return category.fetchone()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return None
        finally:
            conn.close()

    @staticmethod
    def getCategoryByActive():
        conn = connect()
        try:
            categories = conn.execute(
                SELECT_CATEGORY + " WHERE c.active = 1 GROUP BY c.id ORDER BY c.id ASC")
            return categories.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()

    @staticmethod
    def getStatusByCategory(site_id=None):
        conn=connect()
        try:
            rows=conn.execute(
                "SELECT c.name,"
                " COALESCE(SUM(a.status = 'operativo'), 0) AS operative,"
                " COALESCE(SUM(a.status = 'dañado'), 0) AS damaged,"
                " COALESCE(SUM(a.status = 'en reparación'), 0) AS repair,"
                " COALESCE(SUM(a.status = 'de baja'), 0) AS on_leave"
                " FROM categories c"
                " LEFT JOIN assets a ON a.category_id = c.id AND a.active = 1"
                " AND (? IS NULL OR a.site_id = ?)"
                " WHERE c.active = 1"
                " GROUP BY c.id ORDER BY c.name ASC", (site_id, site_id))
            return rows.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()




