import mysql.connector
from mysql.connector import Error
from logger import setup_logger

logger = setup_logger()

class DatabaseManager:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
        except Error as e:
            logger.error(f"Erro ao conectar ao MySQL: {e}")
            self.connection = None

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def verify_user(self, username, password):
        self.connect()
        if not self.connection:
            return False
        cursor = self.connection.cursor()
        try:
            query = "SELECT * FROM users WHERE username = %s AND password = %s"
            cursor.execute(query, (username, password))
            result = cursor.fetchone()
            return result is not None
        except Error as e:
            logger.error(f"Erro ao verificar usuário: {e}")
            return False
        finally:
            cursor.close()
            self.disconnect()

    def add_product(self, name, price):
        self.connect()
        if not self.connection:
            return
        cursor = self.connection.cursor()
        try:
            query = "INSERT INTO products (name, price) VALUES (%s, %s)"
            cursor.execute(query, (name, price))
            self.connection.commit()
        except Error as e:
            logger.error(f"Erro ao adicionar produto: {e}")
        finally:
            cursor.close()
            self.disconnect()

    def get_products(self):
        self.connect()
        if not self.connection:
            return []
        cursor = self.connection.cursor()
        try:
            query = "SELECT * FROM products"
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            logger.error(f"Erro ao buscar produtos: {e}")
            return []
        finally:
            cursor.close()
            self.disconnect()

    def update_product(self, product_id, name, price):
        self.connect()
        if not self.connection:
            return
        cursor = self.connection.cursor()
        try:
            query = "UPDATE products SET name = %s, price = %s WHERE id = %s"
            cursor.execute(query, (name, price, product_id))
            self.connection.commit()
        except Error as e:
            logger.error(f"Erro ao atualizar produto: {e}")
        finally:
            cursor.close()
            self.disconnect()

    def delete_product(self, product_id):
        self.connect()
        if not self.connection:
            return
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM products WHERE id = %s"
            cursor.execute(query, (product_id,))
            self.connection.commit()
        except Error as e:
            logger.error(f"Erro ao deletar produto: {e}")
        finally:
            cursor.close()
            self.disconnect()