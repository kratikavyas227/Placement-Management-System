
from database import get_connection


def show_top_students():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT name, department, cgpa,
                    DENSE_RANK() OVER (
                        PARTITION BY department
                        ORDER BY cgpa DESC
                    ) AS rank
                FROM students
                ORDER BY department, rank
            """)

            print("\nSTUDENT RANKING")

            for row in cur.fetchall():
                print(row)


def show_application_statistics():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    status,
                    COUNT(*) AS total
                FROM applications
                GROUP BY status
                ORDER BY total DESC
            """)

            print("\nAPPLICATION STATISTICS")

            for row in cur.fetchall():
                print(row)


def show_eligible_students():
    job_id = int(input("Enter Job ID: "))

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    s.name,
                    s.department,
                    s.cgpa,
                    j.job_title
                FROM students s
                JOIN jobs j
                    ON s.cgpa >= j.minimum_cgpa
                WHERE j.job_id = %s
                ORDER BY s.cgpa DESC
            """, (job_id,))

            print("\nELIGIBLE STUDENTS")

            for row in cur.fetchall():
                print(row)
