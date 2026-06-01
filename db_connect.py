import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="placement_portal"
)

cursor = conn.cursor()

print("Database Connected Successfully")