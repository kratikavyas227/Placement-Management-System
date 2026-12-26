
from database import get_connection


def add_student():
    name = input("Student name: ")
    email = input("Email: ")
    department = input("Department: ")
    degree = input("Degree: ")
    cgpa = float(input("CGPA: "))
    year = int(input("Graduation year: "))

    if not 0 <= cgpa <= 10:
        print("Invalid CGPA.")
        return

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO students
                (name, email, department, degree,
                 cgpa, graduation_year)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING student_id
            """, (name, email, department, degree, cgpa, year))

            print("Student added. ID:", cur.fetchone()[0])


def view_students():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT student_id, name, email,
                       department, cgpa
                FROM students
                ORDER BY student_id
            """)

            for student in cur.fetchall():
                print(student)


def delete_student():
    student_id = int(input("Student ID: "))

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM students WHERE student_id = %s",
                (student_id,)
            )
            print("Deleted." if cur.rowcount else "Student not found.")
