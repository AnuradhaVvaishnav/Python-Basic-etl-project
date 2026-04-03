import mysql.connector
from mysql.connector import Error
from app.config.settings import (
    MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD,
    MYSQL_DATABASE, MYSQL_PORT
)

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE,
            port=MYSQL_PORT
        )
        return conn
    except Error as e:
        raise Exception(f"MySQL connection failed: {e}")
