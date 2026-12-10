from app.db.db import connect

class CategoryModel:
    def __init__(self, name:str, control:str, active:bool):
        self.name:str=name
        self.control:str=control
        self.active:bool=active
    
    @staticmethod
    def getAllCategories():
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, control, active FROM categories")
            categories = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return []
        finally:
            conn.close()
        return categories

    @staticmethod
    def getCategoryById(category_id:int):
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, control, active FROM categories WHERE id = ?", (category_id,))
            category = cursor.fetchone()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return None
        finally:
            conn.close()
        return category        

    @staticmethod
    def getCategoryByActive(active:bool):
        conn = connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, control, active FROM categories WHERE active = ?", (active,))
            categories = cursor.fetchall()
            cursor.close()
        except Exception as e:
            print(f"Description error: {e}")
            return []
        finally:
            conn.close()
        return categories
