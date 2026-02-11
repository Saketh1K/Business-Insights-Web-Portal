import mysql.connector
from mysql.connector import pooling

class BaseDAO:
    _pool = None

    @classmethod
    def init_pool(cls, config):
        if cls._pool is None:
            try:
                cls._pool = mysql.connector.pooling.MySQLConnectionPool(
                    pool_name="mypool",
                    pool_size=10,
                    pool_reset_session=True,
                    host=config['DB_HOST'],
                    user=config['DB_USER'],
                    password=config['DB_PASSWORD'],
                    database=config['DB_NAME']
                )
                print("Database connection pool initialized.")
            except mysql.connector.Error as err:
                print(f"Error initializing database pool: {err}")
                raise err

    def get_connection(self):
        try:
            return self._pool.get_connection()
        except mysql.connector.Error as err:
            print(f"Error getting connection from pool: {err}")
            raise err
