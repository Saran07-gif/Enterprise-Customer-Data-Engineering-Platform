USE customer_platform;
SHOW TABLES;
SELECT * FROM customers;
SELECT COUNT(*) FROM customers;
SELECT * FROM customers;
SELECT COUNT(*) FROM customers;
SELECT customer_name, purchase_amount
FROM customers;
SELECT *
FROM customers
WHERE purchase_amount > 3000;