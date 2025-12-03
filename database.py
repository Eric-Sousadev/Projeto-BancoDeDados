import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="datasaude_pentecoste",
        port=3306,
        connect_timeout=10
    )
