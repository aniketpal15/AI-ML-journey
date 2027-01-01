/*
Practice Qs 1 :-
Qs: Create a database for your college.
Create a table named Teacher to store (id, name, subject, salary)
Insert following data in the table :

23, "ajay", "math", 50,000
47, "bharat", "english", 60,000
18, "chetan", "chemistry", 45,000
9, "divya","physics", 75,000 


1. Select teachers whose salary is more than 55K
2. Rename the salary column of teacher table to ctc
3. Update salary of all teachers by giving them an increment of 25%
4. Add a new column for teachers called city. The default city should be "Gurgaon"
5. Delete the salary column for teacher table
*/

CREATE TABLE teacher(
    id INT PRIMARY KEY,
    name VARCHAR(30) NOT NULL,
    subject VARCHAR(20),
    salary INT
);


INSERT INTO teacher (id, name, subject, salary)
VALUES 
    (23, "ajay", "math", 50000),
    (47, "bharat", "english", 60000),
    (18, "chetan", "chemistry", 45000),
    (9, "divya","physics", 75000);

SELECT * FROM teacher;


--1.================== Select teachers whose salary is more than 55K ===============================
SELECT * FROM teacher
WHERE salary > 55000;


--2.=============== Rename the salary column of teacher table to ctc =================================
ALTER TABLE teacher
CHANGE COLUMN salary CTC INT;

SELECT * FROM teacher;


-- ================ 3. Update salary of all teachers by giving them an increment of 25% ======================
UPDATE teacher
SET CTC = CTC + (CTC*25)/100;

SELECT * FROM teacher;


-- ==================== 4. Add a new column for teachers called city. The default city should be "Gurgaon" =================
ALTER TABLE teacher
ADD city VARCHAR(20) DEFAULT "Gurgaon";

SELECT * FROM teacher;


-- =============================== 5. Delete the city column for teacher table ========================================
ALTER Table teacher
DROP COLUMN city

SELECT * FROM teacher;


