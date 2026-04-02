import sqlite3
from app.models.db import get_db

con = get_db()
cursor = con.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS students(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               marks INTEGER
               )""")
con.commit()

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

for data in rows:
    id , name, marks = data
    print(id, name, marks)
    
con.close()