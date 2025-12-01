import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",   # padrão do XAMPP é senha vazia
    database="datasaude_pentecoste"
)

cursor = con.cursor()
cursor.execute("SELECT DATABASE();")
print("Conectado ao banco:", cursor.fetchone())
