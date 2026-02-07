import mysql.connector as sql
db=sql.connect(
    user="DB_USER",
    password="DB_PASSWORD",
    host="localhost",
    user_pure=True
)

cr=db.cursor()

cr.execute("use project_db")
cr.execute("select* from user_info")
df=cr.fetchall()

