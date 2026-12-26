
from database import get_connection


def add_job():
    company_id = int(input("Company ID: "))
    title = input("Job title: ")
    job_type = input("Internship or Full-time: ")

    if job_type not in ("Internship", "Full-time"):
        print("Invalid job type.")
        return

    minimum_cgpa = float(input("Minimum CGPA: "))
    package = float(input("Package LPA (enter 0 if unknown): "))
    openings = int(input("Number of openings: "))
    deadline = input("Deadline (YYYY-MM-DD): ")

    if not 0 <= minimum_cgpa <= 10 or openings <= 0:
        print("Invalid eligibility or openings.")
        return

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO jobs
                (company_id, job_title, job_type,
                 minimum_cgpa, package_lpa,
                 openings, deadline)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING job_id
            """, (
                company_id, title, job_type,
                minimum_cgpa, package,
                openings, deadline
            ))

            print("Job created. ID:", cur.fetchone()[0])


def view_jobs():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT j.job_id, c.company_name,
                       j.job_title, j.job_type,
                       j.minimum_cgpa, j.package_lpa
                FROM jobs j
                JOIN companies c
                ON j.company_id = c.company_id
                ORDER BY j.job_id
            """)

            for job in cur.fetchall():
                print(job)
