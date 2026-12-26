# Placement & Internship Management System

A Python and PostgreSQL-based database management application designed to manage student information, company recruitment, job postings, internship applications, and placement analytics.

## Technology Stack

- Python 3
- PostgreSQL 19
- Psycopg 3
- SQL

## Key Features

- Student registration and management
- Company and recruitment management
- Internship and full-time job postings
- CGPA-based eligibility checking
- Application status tracking
- Department-wise placement statistics
- Company-wise selection reports
- Advanced SQL analytics

## Database Design

The system contains four relational tables:

1. Students
2. Companies
3. Jobs
4. Applications

## SQL Concepts Demonstrated

- Primary and Foreign Keys
- INNER JOIN and LEFT JOIN
- GROUP BY and HAVING
- Common Table Expressions
- Window Functions
- DENSE_RANK()
- Aggregate Functions
- Indexing
- Constraints

## Project Structure

```text
Placement_Management_System/
├── main.py
├── database.py
├── students.py
├── companies.py
├── jobs.py
├── applications.py
├── reports.py
├── analytics.py
├── requirements.txt
├── README.md
├── .gitignore
├── sql/
│   ├── schema.sql
│   ├── sample_data.sql
│   └── analytics.sql
└── tests/
    └── test_database.py
```

## Installation

1. Install Python and PostgreSQL.
2. Create a PostgreSQL database named `placement_db`.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Execute the database schema:

```bash
psql -U postgres -d placement_db -f sql/schema.sql
```

5. Configure the `DB_PASSWORD` environment variable.
6. Run the application:

```bash
python main.py
```

## Testing

```bash
python -m unittest discover -s tests -v
```

## Learning Outcomes

This project demonstrates Python programming, relational database design, SQL querying, database connectivity, and automated testing.

## Disclaimer

This is an independent academic portfolio project. It is not an official IIT Roorkee placement management system.