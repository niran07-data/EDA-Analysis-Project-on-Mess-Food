import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Neo@111107",
    port=3306,
    database="vysystem"
)
cursor = con.cursor()
data = cursor.execute("SELECT * FROM emp")
cursor.fetchall()
print("connected.....")
con.commit()
print(data)
