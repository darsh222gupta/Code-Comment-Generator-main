import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="D@rsh123"
)

print("Connected Successfully")