CREATE DATABASE customer_platform;

USE customer_platform;

CREATE TABLE customers (

    customer_id INT PRIMARY KEY,

    customer_name VARCHAR(100),

    gender VARCHAR(20),

    age INT,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    email VARCHAR(100),

    phone VARCHAR(20),

    purchase_amount DECIMAL(10,2),

    purchase_date DATE,

    membership VARCHAR(50)

);