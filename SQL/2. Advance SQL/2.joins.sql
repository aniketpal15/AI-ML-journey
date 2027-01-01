/*
===========================================================================================================
                                                 SQL JOINs
===========================================================================================================
 Definition:                       | GROUPING OVERVIEW                 | QUICK NOTES
 JOINs combine rows from two or    | JOINs                             | - MySQL has no FULL JOIN; use
 more tables based on a related    |  ├── Inner Join                   |   LEFT JOIN UNION RIGHT JOIN.
 column between them.              |  ├── Outer (Left, Right, Full)    | - Anti-Joins: use IS NULL on PK
                                   |  ├── Exclusive (Anti-Joins)       | - Cross: rows(A) x rows(B)
 #     = Included (shaded blue)    |  │    └── Left, Right, Full Excl. |   (MySQL: JOIN w/o ON = CROSS)
 space = Excluded from result      |  ├── Cross Join (Cartesian)       | - Self: aliases are mandatory;
                                   |  └── Self Join (Same Table)       |   use LEFT JOIN to keep NULLs.
===========================================================================================================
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


-- =================================================== 1. INNER JOIN =====================================================
                                  -- +-----------------------------------+
SELECT *                          -- | 1. INNER JOIN                     |
FROM customers                    -- | Only matching rows in A and B.    |
INNER JOIN orders                 -- |                                   |
ON customers.id = orders.id;      -- |       .-------.   .-------.       |
                                  -- |     .'         '.'         '.     |
                                  -- |    /           /#\           \    |
                                  -- |   |     A     |###|     B     |   |
                                  -- |    \           \#/           /    |
                                  -- |     '.         .'.         .'     |
                                  -- |       '-------'   '-------'       |
                                  -- |                                   |
                                  -- | A INNER JOIN B ON A.col = B.col   |
                                  -- +-----------------------------------+


-- ============================================== 2a. LEFT JOIN ==============================================
                                  -- +-----------------------------------+
SELECT *                          -- | 2a. LEFT JOIN (Left Outer Join)   |
FROM customers                    -- | All from A + matching from B.     |
LEFT JOIN orders                  -- |                                   |
ON customers.id = orders.id;      -- |       .-------.   .-------.       |
                                  -- |     .'#########'.'         '.     |
                                  -- |    /###########/#\           \    |
                                  -- |   |#### A ####|###|     B     |   |
                                  -- |    \###########\#/           /    |
                                  -- |     '.#########.'.         .'     |
                                  -- |       '-------'   '-------'       |
                                  -- |                                   |
                                  -- | A LEFT JOIN B ON A.col = B.col    |
                                  -- +-----------------------------------+


-- ============================================== 2b. RIGHT JOIN =============================================
                                  -- +-----------------------------------+
SELECT *                          -- | 2b. RIGHT JOIN (Right Outer Join) |
FROM customers                    -- | All from B + matching from A.     |
RIGHT JOIN orders                 -- |                                   |
ON customers.id = orders.id;      -- |       .-------.   .-------.       |
                                  -- |     .'         '.'#########'.     |
                                  -- |    /           /#\###########\    |
                                  -- |   |     A     |###|#### B ####|   |
                                  -- |    \           \#/###########/    |
                                  -- |     '.         .'.#########.'     |
                                  -- |       '-------'   '-------'       |
                                  -- |                                   |
                                  -- | A RIGHT JOIN B ON A.col = B.col   |
                                  -- +-----------------------------------+


-- ============================================== 2c. FULL JOIN ==============================================
                                  -- +-----------------------------------+
SELECT *                          -- | 2c. FULL JOIN (Full Outer Join)   |
FROM customers                    -- | All rows from both A and B.       |
LEFT JOIN orders                  -- |                                   |
ON customers.id = orders.id       -- |       .-------.   .-------.       |
UNION                             -- |     .'#########'.'#########'.     |
SELECT *                          -- |    /###########/#\###########\    |
FROM customers                    -- |   |#### A ####|###|#### B ####|   |
RIGHT JOIN orders                 -- |    \###########\#/###########/    |
ON customers.id = orders.id;      -- |     '.#########.'.#########.'     |
                                  -- |       '-------'   '-------'       |
                                  -- |                                   |
                                  -- | MySQL: LEFT UNION RIGHT JOIN      |
                                  -- +-----------------------------------+


-- ========================================= 3a. LEFT EXCLUSIVE JOIN =========================================
                                  -- +-----------------------------------+
SELECT *                          -- | 3a. LEFT EXCLUSIVE JOIN           |
FROM customers                    -- | Rows ONLY in A (no match in B).   |
LEFT JOIN orders                  -- |                                   |
ON customers.id = orders.id       -- |       .-------.   .-------.       |
WHERE orders.id IS NULL;          -- |     .'#########'.'         '.     |
                                  -- |    /###########/ \           \    |
                                  -- |   |#### A ####|   |     B     |   |
                                  -- |    \###########\ /           /    |
                                  -- |     '.#########.'.         .'     |
                                  -- |       '-------'   '-------'       |
                                  -- |                                   |
                                  -- | Left Join + WHERE B.col IS NULL   |
                                  -- +-----------------------------------+


-- ======================================== 3b. RIGHT EXCLUSIVE JOIN =========================================
                                  -- +-----------------------------------+
SELECT *                          -- | 3b. RIGHT EXCLUSIVE JOIN          |
FROM customers                    -- | Rows ONLY in B (no match in A).   |
RIGHT JOIN orders                 -- |                                   |
ON customers.id = orders.id       -- |       .-------.   .-------.       |
WHERE customers.id IS NULL;       -- |     .'         '.'#########'.     |
                                  -- |    /           / \###########\    |
                                  -- |   |     A     |   |#### B ####|   |
                                  -- |    \           \ /###########/    |
                                  -- |     '.         .'.#########.'     |
                                  -- |       '-------'   '-------'       |
                                  -- |                                   |
                                  -- | Right Join + WHERE A.col IS NULL  |
                                  -- +-----------------------------------+


-- ========================================= 3c. FULL EXCLUSIVE JOIN =========================================
                                  -- +-----------------------------------+
SELECT *                          -- | 3c. FULL EXCLUSIVE JOIN           |
FROM customers                    -- | Rows in A or B only (no matches). |
LEFT JOIN orders                  -- |                                   |
ON customers.id = orders.id       -- |       .-------.   .-------.       |
WHERE orders.id IS NULL           -- |     .'#########'.'#########'.     |
UNION                             -- |    /###########/ \###########\    |
SELECT *                          -- |   |#### A ####|   |#### B ####|   |
FROM customers                    -- |    \###########\ /###########/    |
RIGHT JOIN orders                 -- |     '.#########.'.#########.'     |
ON customers.id = orders.id       -- |       '-------'   '-------'       |
WHERE customers.id IS NULL;       -- |                                   |
                                  -- | A.col IS NULL OR B.col IS NULL    |
                                  -- +-----------------------------------+


-- ============================================== 4. CROSS JOIN ==============================================
                                  -- +-----------------------------------+
SELECT *                          -- | 4. CROSS JOIN (Cartesian Product) |
FROM customers                    -- | Every row in A x every row in B.  |
CROSS JOIN orders;                -- |                                   |
                                  -- |     .----.             .----.     |
                                  -- |     | A1 |--.       .--| B1 |     |
                                  -- |     | A2 |--+---X---+--| B2 |     |
                                  -- |     | A3 |--'       '--| B3 |     |
                                  -- |     '----'             '----'     |
                                  -- |       A       A x B       B       |
                                  -- |    No ON clause (all combos)      |
                                  -- |                                   |
                                  -- | SELECT * FROM A CROSS JOIN B;     |
                                  -- +-----------------------------------+
-- =============================================== 5. SELF JOIN ==============================================
                                  -- +-----------------------------------+
SELECT *                          -- | 5. SELF JOIN (Same Table)         |
FROM customers AS a               -- | Joins a table to itself w/ alias. |
JOIN customers AS b               -- |                                   |
ON a.id = b.id;                   -- |   .-----------.   .-----------.   |
                                  -- |   | Table (a) |-->| Table (b) |   |
                                  -- |   |   row x   |   |   row y   |   |
                                  -- |   '-----------'   '-----------'   |
                                  -- |                                   |
                                  -- |   Same table, two aliases (a, b)  |
                                  -- |   e.g. emp (a) -> manager (b)     |
                                  -- |                                   |
                                  -- | T a JOIN T b ON a.ref_id = b.id   |
                                  -- +-----------------------------------+