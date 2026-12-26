
INSERT INTO students
(name, email, department, degree, cgpa, graduation_year)
VALUES
('Rahul Sharma', 'rahul@example.com',
 'Computer Science', 'MTech', 8.20, 2027),

('Priya Verma', 'priya@example.com',
 'Computational Materials Engineering', 'MTech', 8.50, 2027),

('Aman Gupta', 'aman@example.com',
 'Computer Science', 'MTech', 7.60, 2027),

('Neha Singh', 'neha@example.com',
 'Computational Materials Engineering', 'MTech', 9.10, 2027);


INSERT INTO companies
(company_name, industry, location)
VALUES
('Tech Solutions', 'IT', 'Bangalore'),
('Data Systems', 'Analytics', 'Hyderabad'),
('AI Research Labs', 'Technology', 'Pune');


INSERT INTO jobs
(company_id, job_title, job_type, minimum_cgpa,
 package_lpa, openings, deadline)
VALUES
(1, 'Python Developer', 'Full-time', 7.00,
 12.00, 5, '2027-03-30'),

(2, 'Data Analyst Intern', 'Internship', 7.50,
 0.00, 3, '2027-03-30'),

(3, 'Research Assistant', 'Internship', 8.00,
 0.00, 2, '2027-03-30');
