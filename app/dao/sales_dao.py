from app.dao.base_dao import BaseDAO

class SalesDAO(BaseDAO):
    def bulk_create(self, sales_data):
        """
        sales_data: list of tuples (product_id, region_id, quantity, total_amount, sale_date)
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO sales (product_id, region_id, quantity, total_amount, sale_date) 
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.executemany(query, sales_data)
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def get_total_sales_by_region(self):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT r.name as region, SUM(s.total_amount) as total_sales
                FROM sales s
                JOIN regions r ON s.region_id = r.id
                GROUP BY r.name
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
            
    def get_total_sales_by_category(self):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT p.category, SUM(s.total_amount) as total_sales
                FROM sales s
                JOIN products p ON s.product_id = p.id
                GROUP BY p.category
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def get_monthly_sales_trend(self):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT DATE_FORMAT(sale_date, '%Y-%m') as month, SUM(total_amount) as total_sales
                FROM sales
                GROUP BY month
                ORDER BY month
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
