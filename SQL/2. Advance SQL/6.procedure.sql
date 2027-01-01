-- =================== SQL STORED PROCEDURES ===================
-- Overview:
-- A stored procedure is a saved block of SQL statements stored
-- in the DB and executed with CALL to reuse logic cleanly.
--
-- Parameters (IN / OUT / INOUT):
-- - IN    (default): input only; caller variable is unchanged.
-- - OUT            : output only (starts NULL); pass @var.
-- - INOUT          : input + output; pass initialized @var.
-- * Use SELECT col INTO param to assign a value (not print it).
-- * OUT and INOUT require @var when calling (no raw literals).
--
-- Variables:
-- - Local (inside BEGIN...END, must be declared at the top):
--     DECLARE total INT DEFAULT 0;
--     SET total = total + 10;
--     SELECT amount INTO total FROM orders LIMIT 1;
-- - Session (used for CALL / OUT / INOUT, lives per session):
--     SET @c = 5;
--     CALL p(1, @b, @c);
--     SELECT @b, @c;
--
-- Syntax (MySQL):
-- DELIMITER $$
-- CREATE PROCEDURE p(IN a INT, OUT b VARCHAR(20), INOUT c INT)
-- BEGIN
--     DECLARE temp INT DEFAULT 0;
--     SELECT col INTO b FROM tbl WHERE id = a LIMIT 1;
--     SET c = c + temp;
-- END $$
-- DELIMITER ;
--
-- Manage & Quick Rules:
-- - Call : CALL p(1, @b, @c);
-- - Drop : DROP PROCEDURE IF EXISTS p;
-- - List : SHOW PROCEDURE STATUS WHERE Db = 'ai_ml_notes';
-- - View : SHOW CREATE PROCEDURE p;
-- - DELIMITER $$ keeps ';' inside BEGIN...END from ending it.
-- - Run CALL + SELECT @var together (same session).
-- - LIMIT 1 avoids Error 1172 if SELECT INTO matches >1 row.
-- - Unlike functions, procedures use CALL & OUT (no RETURN).
-- =============================================================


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




--================================= Create Procedure ==============================================

DELIMITER $$
CREATE PROCEDURE find_name(IN cos_id INT )
BEGIN 
SELECT name FROM customers
WHERE id = cos_id;
END $$
DELIMITER ;

CALL find_name(1)

DROP PROCEDURE IF EXISTS find_name;



DELIMITER $$
CREATE PROCEDURE find_name(IN cos_id INT , OUT cos_name VARCHAR(20))
BEGIN 
SELECT name INTO cos_name FROM customers
WHERE id = cos_id;
END $$
DELIMITER ;

CALL find_name(1, @cosname);
SELECT @cosname;

DROP PROCEDURE IF EXISTS find_name;