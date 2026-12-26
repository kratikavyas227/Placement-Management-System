
from database import get_connection


def placement_summary():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    COUNT(*) AS total_applications,
                    COUNT(*) FILTER (
                        WHERE status = 'Selected'
                    ) AS selected,
                    COUNT(*) FILTER (
                        WHERE status = 'Rejected'
                    ) AS rejected,
                    COUNT(*) FILTER (
                        WHERE status = 'Shortlisted'
                    ) AS shortlisted
                FROM applications
            """)

            print("\nPLACEMENT SUMMARY")
            print(cur.fetchone())


def company_report():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    c.company_name,
                    COUNT(a.application_id) AS applications,
                    COUNT(a.application_id) FILTER (
                        WHERE a.status = 'Selected'
                    ) AS selected
                FROM companies c
                LEFT JOIN jobs j
                    ON c.company_id = j.company_id
                LEFT JOIN applications a
                    ON j.job_id = a.job_id
                GROUP BY c.company_id, c.company_name
                ORDER BY selected DESC
            """)

            for row in cur.fetchall():
                print(row)


def department_report():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    s.department,
                    COUNT(DISTINCT s.student_id) AS students,
                    COUNT(a.application_id) AS applications,
                    COUNT(a.application_id) FILTER (
                        WHERE a.status = 'Selected'
                    ) AS selected
                FROM students s
                LEFT JOIN applications a
                    ON s.student_id = a.student_id
                GROUP BY s.department
                ORDER BY selected DESC
            """)

            for row in cur.fetchall():
                print(row)
