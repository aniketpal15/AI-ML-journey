
-- ========================================================================================
--                                      SQL VIEWS
-- ========================================================================================
-- Overview:
-- A view is a virtual table defined by a saved SELECT query.
-- It stores no row data—each query runs against the live base
-- tables to simplify JOINs, hide columns, and reuse logic.
--
-- Key Properties:
-- - Virtual & dynamic: no stored data; always shows live changes.
-- - Shared namespace: cannot share a name with an existing table.
-- - Unique columns: no duplicate column names (avoid JOIN SELECT *).
-- - Security: restrict access to specific columns/rows cleanly.
-- - No auto-cache/indexes/params: queries base tables every time.
-- - Dependency: dropping/renaming base columns breaks the view.
-- - Updatable only if simple: read-only with GROUP BY, aggregates,
--   DISTINCT, HAVING, UNION, LIMIT, or SELECT subqueries.
-- - WITH CHECK OPTION: blocks writes failing the WHERE condition.
-- - Nestable: views can query other views (avoid deep chains).
--
-- Syntax (MySQL):
-- CREATE [OR REPLACE] VIEW view_name AS SELECT ...;
-- ALTER VIEW view_name AS SELECT ...;
-- SELECT * FROM view_name;
-- DROP VIEW IF EXISTS view_name;
-- SHOW FULL TABLES WHERE Table_type = 'VIEW';
--
-- Quick Rules:
-- - Dropping a view never deletes base table data.
-- - Apply ORDER BY when querying the view, not inside it.
-- - Cannot reference TEMPORARY tables.
-- ===================================================

-- ===================================== customers table ===========================================================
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


-- ============================================ Create view ===========================================================
CREATE VIEW small_customers AS
SELECT id,name FROM customers ;

SELECT * FROM small_customers;


DROP VIEW small_customers;





 