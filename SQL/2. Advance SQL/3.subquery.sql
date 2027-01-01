/*
============================================== SUB QUERIES ====================================================
A Subquery or Inner query or a Nested query is a query within
another SQL query. It involves 2 select statements.

Syntax:-
SELECT column(s)
FROM table_name
WHERE col_name operator
( subquery );

*/

-- ====================================== Create Two Tables (customers, orders) ==========================================
-- ========================== customers table ============================
CREATE TABLE customers(
    id INT,
    name VARCHAR(10),
    city VARCHAR(10)
);
INSERT INTO customers (id, name, city)
VALUES
    (1, 'Alice', 'Mumbai'),
    (2, 'Bob', 'Delhi'),
    (3, 'Charlie', 'Bangalore'),
    (4, 'David', 'Mumbai');
SELECT * FROM customers;

-- ============================ orders table =============================
CREATE TABLE orders(
    order_id INT,
    id INT,
    amount INT
);
INSERT INTO orders (order_id, id, amount)
VALUES
    (101, 1, 500),
    (102, 1, 900),
    (103, 2, 300),
    (104, 5, 700);
SELECT * FROM orders;



-- ============================================== SUB QUERIES CODES ====================================================
-- =================== SUB QUERIES WITH WHERE ===============
SELECT *
FROM orders
WHERE amount > (                
    SELECT AVG(amount)              
    FROM orders                 
);

-- =================== SUB QUERIES WITH SELECT ===============
SELECT name , 
(  Select COUNT(*)  
   FROM orders as o                         
   WHERE o.id = c.id     
) as Cnt                         
FROM customers c;

-- =================== SUB QUERIES WITH FROM ===============
SELECT summery.id, summery.average
FROM
(   SELECT id,AVG(amount) as average
    FROM orders
    GROUP BY id
) as summery;

