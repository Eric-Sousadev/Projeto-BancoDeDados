# database.py → versão 100% funcional com XAMPP 2024/2025
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="datasaude_pentecoste",
        port=3306,           # ← troca aqui pelo número que aparece no XAMPP verde
        connect_timeout=10
    )