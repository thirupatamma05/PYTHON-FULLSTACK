import mysql.connector
openConnection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="xyz"
)
if openConnection is connected():
    print("Database connected")
else:
    print("not connected")