import sqlite3
from app.db.db import connect

# Cada categoría con el número de activos que tiene
SELECT_CATEGORY = (
    "SELECT c.id, c.name, c.control, c.active, COALESCE(SUM(a.current_stock), 0) AS total_assets"
    " FROM categories c"
    " LEFT JOIN assets a ON a.category_id = c.id")

class CategoryModel:
    def __init__(self, name:str, control:str, active:bool):
        self.name:str=name
        self.control:str=control
        self.active:bool=active

    @staticmethod
    def getAllCategories():
        conn = connect()
        try:
            categories = conn.execute(SELECT_CATEGORY + " GROUP BY c.id ORDER BY c.name ASC")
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
    def getCategoryByActive(active:bool):
        conn = connect()
        try:
            categories = conn.execute(
                SELECT_CATEGORY + " WHERE c.active = ? GROUP BY c.id ORDER BY c.name ASC", (active,))
            return categories.fetchall()
        except sqlite3.Error as error:
            print("Description error: ", error)
            return []
        finally:
            conn.close()


