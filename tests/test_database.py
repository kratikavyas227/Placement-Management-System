
import unittest

from database import get_connection


class TestPlacementDatabase(unittest.TestCase):

    def test_database_connection(self):
        with get_connection() as conn:
            self.assertIsNotNone(conn)

    def test_students_table(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT COUNT(*)
                    FROM information_schema.tables
                    WHERE table_schema = 'public'
                    AND table_name = 'students'
                """)

                self.assertEqual(cur.fetchone()[0], 1)

    def test_companies_table(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT COUNT(*)
                    FROM information_schema.tables
                    WHERE table_schema = 'public'
                    AND table_name = 'companies'
                """)

                self.assertEqual(cur.fetchone()[0], 1)

    def test_jobs_table(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT COUNT(*)
                    FROM information_schema.tables
                    WHERE table_schema = 'public'
                    AND table_name = 'jobs'
                """)

                self.assertEqual(cur.fetchone()[0], 1)

    def test_applications_table(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT COUNT(*)
                    FROM information_schema.tables
                    WHERE table_schema = 'public'
                    AND table_name = 'applications'
                """)

                self.assertEqual(cur.fetchone()[0], 1)


if __name__ == "__main__":
    unittest.main()
