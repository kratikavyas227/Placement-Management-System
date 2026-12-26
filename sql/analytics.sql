
-- 1. Total students
SELECT COUNT(*) AS total_students
FROM students;


-- 2. Average CGPA by department
SELECT
    department,
    ROUND(AVG(cgpa), 2) AS average_cgpa
FROM students
GROUP BY department;


-- 3. Top 3 students by CGPA
SELECT name, department, cgpa
FROM students
ORDER BY cgpa DESC
LIMIT 3;


-- 4. Company-wise applications
SELECT
    c.company_name,
    COUNT(a.application_id) AS total_applications
FROM companies c
LEFT JOIN jobs j
    ON c.company_id = j.company_id
LEFT JOIN applications a
    ON j.job_id = a.job_id
GROUP BY c.company_name;


-- 5. Selection statistics
SELECT
    status,
    COUNT(*) AS total
FROM applications
GROUP BY status;


-- 6. Department ranking using window function
SELECT
    name,
    department,
    cgpa,
    DENSE_RANK() OVER (
        PARTITION BY department
        ORDER BY cgpa DESC
    ) AS department_rank
FROM students;


-- 7. Students who haven't applied
SELECT
    s.student_id,
    s.name
FROM students s
LEFT JOIN applications a
    ON s.student_id = a.student_id
WHERE a.application_id IS NULL;


-- 8. CTE: Selection statistics by department
WITH department_stats AS (
    SELECT
        s.department,
        COUNT(DISTINCT s.student_id) AS total_students,
        COUNT(a.application_id) FILTER (
            WHERE a.status = 'Selected'
        ) AS selections
    FROM students s
    LEFT JOIN applications a
        ON s.student_id = a.student_id
    GROUP BY s.department
)
SELECT *
FROM department_stats
ORDER BY selections DESC;


-- 9. Application success percentage
SELECT
    COUNT(*) AS total_applications,
    COUNT(*) FILTER (
        WHERE status = 'Selected'
    ) AS selected,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE status = 'Selected'
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS success_percentage
FROM applications;
