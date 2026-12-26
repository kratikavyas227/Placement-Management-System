
from database import get_connection


def apply_job():
    student_id = int(input("Student ID: "))
    job_id = int(input("Job ID: "))

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT s.cgpa, j.minimum_cgpa, j.deadline
                FROM students s
                CROSS JOIN jobs j
                WHERE s.student_id = %s
                AND j.job_id = %s
            """, (student_id, job_id))

            result = cur.fetchone()

            if result is None:
                print("Student or job not found.")
                return

            cgpa, minimum, deadline = result

            cur.execute(
                "SELECT CURRENT_DATE"
            )
            today = cur.fetchone()[0]

            if cgpa < minimum:
                print("Not eligible based on CGPA.")
                return

            if deadline is not None and today > deadline:
                print("Application deadline has passed.")
                return

            cur.execute("""
                INSERT INTO applications
                (student_id, job_id)
                VALUES (%s, %s)
                ON CONFLICT (student_id, job_id)
                DO NOTHING
                RETURNING application_id
            """, (student_id, job_id))

            result = cur.fetchone()

            if result:
                print("Application successful. ID:", result[0])
            else:
                print("Already applied.")


def update_status():
    application_id = int(input("Application ID: "))

    status = input(
        "New status (Applied/Shortlisted/Interview/Selected/Rejected): "
    )

    valid_statuses = {
        "Applied", "Shortlisted", "Interview",
        "Selected", "Rejected"
    }

    if status not in valid_statuses:
        print("Invalid status.")
        return

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE applications
                SET status = %s
                WHERE application_id = %s
            """, (status, application_id))

            print("Updated." if cur.rowcount else "Application not found.")


def view_applications():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT a.application_id,
                       s.name,
                       j.job_title,
                       c.company_name,
                       a.status
                FROM applications a
                JOIN students s
                  ON a.student_id = s.student_id
                JOIN jobs j
                  ON a.job_id = j.job_id
                JOIN companies c
                  ON j.company_id = c.company_id
                ORDER BY a.application_id
            """)

            for application in cur.fetchall():
                print(application)
