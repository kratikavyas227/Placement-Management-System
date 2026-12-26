CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    department VARCHAR(100) NOT NULL,
    degree VARCHAR(50),
    cgpa NUMERIC(4,2) CHECK (cgpa BETWEEN 0 AND 10),
    graduation_year INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE companies (
    company_id SERIAL PRIMARY KEY,
    company_name VARCHAR(150) UNIQUE NOT NULL,
    industry VARCHAR(100),
    location VARCHAR(100)
);

CREATE TABLE jobs (
    job_id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(company_id)
        ON DELETE CASCADE,
    job_title VARCHAR(150) NOT NULL,
    job_type VARCHAR(30) CHECK (
        job_type IN ('Internship', 'Full-time')
    ),
    minimum_cgpa NUMERIC(4,2) DEFAULT 0
        CHECK (minimum_cgpa BETWEEN 0 AND 10),
    package_lpa NUMERIC(8,2),
    openings INTEGER DEFAULT 1 CHECK (openings > 0),
    deadline DATE
);

CREATE TABLE applications (
    application_id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(student_id)
        ON DELETE CASCADE,
    job_id INTEGER REFERENCES jobs(job_id)
        ON DELETE CASCADE,
    application_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(30) DEFAULT 'Applied'
        CHECK (status IN (
            'Applied',
            'Shortlisted',
            'Interview',
            'Selected',
            'Rejected'
        )),
    UNIQUE(student_id, job_id)
);

CREATE INDEX idx_students_department
ON students(department);

CREATE INDEX idx_applications_status
ON applications(status);

CREATE INDEX idx_jobs_company
ON jobs(company_id);