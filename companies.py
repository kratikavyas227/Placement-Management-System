
from database import get_connection


def add_company():
    name = input("Company name: ")
    industry = input("Industry: ")
    location = input("Location: ")

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO companies
                (company_name, industry, location)
                VALUES (%s, %s, %s)
                RETURNING company_id
            """, (name, industry, location))

            print("Company ID:", cur.fetchone()[0])


def view_companies():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT company_id, company_name,
                       industry, location
                FROM companies
                ORDER BY company_name
            """)

            for company in cur.fetchall():
                print(company)
