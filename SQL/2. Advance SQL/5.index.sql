-- ====================================== SQL INDEXES ======================================================
-- Overview:-
-- An index is a lookup structure (B-Tree in MySQL InnoDB)
-- that finds rows fast—O(log N)—instead of scanning the
-- whole table—O(N), just like a book's index.
--
-- Key Types:-
-- - Primary (Clustered): auto on PK (1 per table).
-- - Secondary: extra index pointing to the PK.
-- - Single / Composite: 1 col vs. 2+ cols (id, name).
-- - Unique: prevents duplicates (auto on UNIQUE).
-- - Full-Text / Spatial: text search / geometric data.
--
-- Leftmost Prefix Rule — for (a, b, c):
-- Uses index for (a), (a, b), (a, b, c)—not (b) or (c).
--
-- Trade-offs:-
-- + Faster WHERE, JOIN, ORDER BY, GROUP BY, MIN/MAX.
-- - Uses extra space; slows INSERT, UPDATE, DELETE.
-- - Avoid on tiny tables, low-cardinality cols (yes/no),
--   or cols wrapped in functions (e.g., UPPER(city)).
--
-- Syntax (MySQL):-
-- CREATE [UNIQUE] INDEX idx_name ON tbl (col1, col2);
-- SHOW INDEX FROM tbl;
-- DROP INDEX idx_name ON tbl;
-- EXPLAIN SELECT * FROM tbl WHERE col1 = val;
--
-- Quick Rules:-
-- - Dropping an index never deletes table data.
-- - PK, UNIQUE, and FK cols are auto-indexed in InnoDB.
-- - Tiny tables may skip the index (scan is cheaper).
-- ===========================================================================================================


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




CREATE INDEX name_id ON customers (id, name);

SHOW INDEX FROM customers;

DROP INDEX name_id ON customers;