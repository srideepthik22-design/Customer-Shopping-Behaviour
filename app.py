
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="ChooseYourOwnStrongPassword@26",
    database="csb"
)

if connection.is_connected():
    print("MySQL connected successfully")
else:
    print("MySQL connection failed")


