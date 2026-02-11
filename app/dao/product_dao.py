from app.dao.base_dao import BaseDAO

class ProductDAO(BaseDAO):
    def get_all(self):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM products")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def create(self, name, category, price, cost):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            query = "INSERT INTO products (name, category, price, cost) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (name, category, price, cost))
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()
    
    def bulk_create(self, products):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            query = "INSERT INTO products (name, category, price, cost) VALUES (%s, %s, %s, %s)"
            cursor.executemany(query, products)
            conn.commit()
        finally:
            cursor.close()
            conn.close()
