import random
from faker import Faker
from app.dao.product_dao import ProductDAO
from app.dao.sales_dao import SalesDAO
from app.dao.base_dao import BaseDAO

fake = Faker()

class IngestionService:
    def __init__(self):
        self.product_dao = ProductDAO()
        self.sales_dao = SalesDAO()
        self.base_dao = BaseDAO()

    def generate_mock_data(self, num_records=1000):
        # 1. Ensure Regions exist (Already in init.sql, but let's fetch IDs)
        conn = self.base_dao.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id FROM regions")
        regions = [r['id'] for r in cursor.fetchall()]
        cursor.close()
        conn.close()

        if not regions:
            raise Exception("No regions found in DB. Run init.sql first.")

        # 2. Generate Products if few exist
        products_data = []
        categories = ['Electronics', 'Home & Garden', 'Fashion', 'Automotive', 'Sports']
        for _ in range(20): # Create 20 random products
            name = fake.sentence(nb_words=3)
            category = random.choice(categories)
            price = round(random.uniform(10, 500), 2)
            cost = round(price * random.uniform(0.5, 0.8), 2)
            products_data.append((name, category, price, cost))
        
        self.product_dao.bulk_create(products_data)
        
        # Fetch Product IDs
        conn = self.base_dao.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, price FROM products")
        products = cursor.fetchall() # List of dicts
        cursor.close()
        conn.close()

        if not products:
             raise Exception("Failed to create products.")

        # 3. Generate Sales
        sales_data = []
        for _ in range(num_records):
            product = random.choice(products)
            region_id = random.choice(regions)
            quantity = random.randint(1, 10)
            total_amount = float(product['price']) * quantity
            sale_date = fake.date_time_between(start_date='-1y', end_date='now')
            
            sales_data.append((product['id'], region_id, quantity, total_amount, sale_date))

        self.sales_dao.bulk_create(sales_data)
        
        return len(sales_data)
