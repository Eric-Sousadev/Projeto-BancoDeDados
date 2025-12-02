# db_test.py
import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="datasaude_pentecoste",
        port=3306
    )
    print("CONECTOU COM SUCESSO!")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM agendamentos")
    total = cursor.fetchone()[0]
    print(f"Total de agendamentos na tabela: {total}")
    cursor.close()
    conn.close()
except Exception as e:
    print("FALHOU:", e)