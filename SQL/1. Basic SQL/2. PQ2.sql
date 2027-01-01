/* 
Practice Qs 2 :-
Qs: Create a table to store student info (roll_no, name, city, marks).
Insert following data in the table :
110, "adam", "Delhi", 76
108, "bob", "Mumbai", 65
124, "casey", "Pune", 94
112, "duke", "Pune", 80

1. Select all students who scored 75+
2. Find names of all cities where students are from
3. Find the maximum marks of students from each city
4. Find the average of the class
5· Add a new column grade, assign grade such that :
            marks > 80, grade = O
            marks 70-80, grade = A
            marks 60-70, grade = B
*/



CREATE TABLE student(
    roll_no INT,
    name VARCHAR(20),
    city VARCHAR(20),
    marks INT
);


INSERT INTO student
(roll_no,name,city,marks)
VALUES 
    (110, "adam", "Delhi", 76),
    (108, "bob", "Mumbai", 65),
    (124, "casey", "Pune", 94),
    (112, "duke", "Pune", 80);

SELECT * FROM student;




-- ================================== 1. Select all students who scored 75+ =================================
SELECT * from student
WHERE marks>75


-- ================================== 2. Find names of all cities where students are from =================================
SELECT DISTINCT city from student;


-- ================================== 3. Find the maximum marks of students from each city =================================
SELECT city , MAX(marks)
From student
GROUP BY city;


-- ================================== 4. Find the average of the class =================================
SELECT AVG(marks) FROM student;


/* ================================== 5· Add a new column grade, assign grade such that :
                                                                   marks > 80, grade = O
                                                                   marks 70-80, grade = A
                                                                   marks 60-70, grade = B ================================= */
ALTER TABLE student 
ADD grade VARCHAR(2) DEFAULT "c" ;
SELECT * FROM student;

UPDATE student
SET grade = "o"
WHERE marks > 80;
SELECT * FROM student;

UPDATE student
SET grade = "A"
WHERE marks > 70 AND marks <= 80;
SELECT * FROM student;

UPDATE student
SET grade = "B"
WHERE marks > 60 AND marks <= 70;
SELECT * FROM student;
