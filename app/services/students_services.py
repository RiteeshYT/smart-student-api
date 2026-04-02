from app.models.db import get_db

def add_student(name, marks):
     
    try:
      conn = get_db()
      cursor = conn.cursor()
  
      cursor.execute("INSERT INTO students(name, marks) VALUES (?, ?)",(name, marks))
      
      conn.commit()
      conn.close()
      
      return True
    except Exception as e:
        print("error:", e)
        return False

def get_students():

    try:
     conn = get_db()
     cursor = conn.cursor()
 
     cursor.execute("SELECT * FROM students")
     data = cursor.fetchall()
     conn.close() 

     students = []
     for info in data:
         students.append({
             "id" : info[0],
             "name" : info[1],
             "marks" : info[2]
         })
    
     return students
    except Exception as e:
        print("error:", e)
        return False

def delete_students(id):
    try:
     conn = get_db()
     cursor = conn.cursor()
     cursor.execute("DELETE FROM students WHERE id = ?", (id,))
     conn.commit()
 
     if cursor.rowcount == 0:
         conn.close()
         return False
     
     conn.close()
     return True
    except Exception as e:
        print("error:", e)
        return False

def update_students(id, name, marks):
    try:
     conn = get_db()
     cursor = conn.cursor()
     cursor.execute("UPDATE students SET name = ?, marks = ? WHERE id = ?", (name, marks, id))
     conn.commit()
 
     if cursor.rowcount == 0:
         conn.close()
         return False
    
     conn.close()
     return True
    except Exception as e:
        print("error:", e)
        return False