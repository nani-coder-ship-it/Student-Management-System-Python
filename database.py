import sqlite3

def connect_db():
    conn = sqlite3.connect("student.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        department TEXT
    )
    """)
    conn.commit()
    conn.close()
def add_student(name,age,department):
    conn=connect_db()
    cursor=conn.cursor()
    cursor.execute(
        "INSERT INTO students (name,age,department) VALUES (?,?,?)",
        (name,age,department)
    )

    conn.commit()
    conn.close()
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()
    return students
def update_student(student_id, name, age, department):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, department = ?
        WHERE id = ?
    """, (name, age, department, student_id))

    conn.commit()
    conn.close()
def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

