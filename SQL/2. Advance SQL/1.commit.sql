/*
-- =================================== Transaction Theory =================================

Transactions :-
ACID Properties
. Atomicity - All statements succeed or none succeed.
. Consistency - Data moves from one valid state to another.
. Isolation - Parallel transactions don't interfere.
. Durability - Committed data is permanently saved.

*/

SELECT @@autocommit ;

SET autocommit = 1 ; -- Enable aurocommit

SET autocommit = 0 ; -- Disable autocommit

SELECT @@autocommit; -- Show autocommit value



-- =================================== Create Table set values =================================
CREATE TABLE account(
    id INT KEY AUTO_INCREMENT,
    name VARCHAR(20),
    balance DECIMAL(10,2)
);

INSERT INTO account 
(name,balance)
VALUES 
    ('Adam', 500.00),
    ('Bob', 300.00),
    ('Charlie', 1000.00);

SELECT * from account;





-- =================================== Start and commit in Transaction =================================
START TRANSACTION;
UPDATE account SET balance = balance - 50 
WHERE id =1;
update account SET balance = balance + 50
WHERE id = 2;
COMMIT

SELECT * from account;






-- ================================================== Save Point =========================================
START TRANSACTION;
UPDATE account 
SET balance = balance + 500 
WHERE id = 1;
SAVEPOINT after_wallet_topup;
UPDATE account 
SET balance = balance + 10 
WHERE id = 1; 
ROLLBACK TO after_wallet_topup;
COMMIT;

SELECT * from account;









