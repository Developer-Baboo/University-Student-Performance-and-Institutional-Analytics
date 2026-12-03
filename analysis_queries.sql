-- University Student Performance Analysis
-- Assumes the cleaned data is loaded into a MySQL table named students.

-- 1. Total students
SELECT COUNT(DISTINCT student_id) AS total_students
FROM students;

-- 2. Overall average marks
SELECT ROUND(AVG(marks), 2) AS average_marks
FROM students;

-- 3. Department-wise student count and average marks
SELECT department,
       COUNT(DISTINCT student_id) AS total_students,
       ROUND(AVG(marks), 2) AS average_marks
FROM students
GROUP BY department
ORDER BY total_students DESC;

-- 4. Department-wise pass percentage (pass mark = 50)
SELECT department,
       COUNT(*) AS total_students,
       SUM(CASE WHEN marks >= 50 THEN 1 ELSE 0 END) AS passed,
       ROUND(100.0 * SUM(CASE WHEN marks >= 50 THEN 1 ELSE 0 END)
             / COUNT(*), 2) AS pass_percentage
FROM students
GROUP BY department;

-- 5. Semester-wise performance
SELECT semester,
       COUNT(*) AS total_students,
       ROUND(AVG(marks), 2) AS average_marks
FROM students
GROUP BY semester
ORDER BY semester;

-- 6. Students who may need academic support
SELECT student_id, student_name, department, semester, marks
FROM students
WHERE marks < 50
ORDER BY marks ASC;
