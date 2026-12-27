""" 
# SQL = Structured Query Language
# SQL is a programming language used to manage and manipulate relational databases.
# It allows users to create, read, update, and delete data in a database.
# SQL is widely used in various applications, including web development, data analysis.

# database= A structured collection of data that is stored and accessed electronically.
# types of databases:
# 1. Relational Databases: These databases store data in tables with rows and columns. = (sql is used)
# 2.non-relational databases: These databases store data in a non-tabular format, such as key-value pairs, documents, or graphs. = (Nosql is used)

# DBMS = Database Management System
# A DBMS is software that allows users to create, manage, and interact with databases.
# Mysql is used here as a DBMS to manage the relational database.

// ALL TOPICS COVERED IN THIS FILE: (mentioned in order and represented with ###)

1. Basic SQL commands  
2. Database creation and management commands  
3. Table creation and managemet commands  
4. Data manipulation commands  
5. SELECT statement  
6. Update and delete commands in tables  
7. AUTOCOMMIT, COMMIT, and ROLLBACK  
8. Current date and time functions  
9. UNIQUE constraint  
10. NOT NULL constraint  
11. CHECK constraint  
12. DEFAULT constraint  
13. PRIMARY KEY constraint  
14. AUTO_INCREMENT  
15. FOREIGN KEY constraint  
16. JOIN operations  
17. FUNCTIONS  
18. LOGICAL OPERATORS  
19. WILDCARDS  
20. ORDER BY clause  
21. LIMIT clause  
22. UNION operator  
23. SELF JOIN  
24. VIEW  
25. INDEX  
26. SUBQUERIES  
27. GROUP BY clause  
28. ROLLUP  
29. ON DELETE and ON UPDATE  
30. TRIGGERS  

### Basic SQL commands:
# 1. SELECT: Used to retrieve data from a database.
# 2. INSERT: Used to add new data to a database.
# 3. UPDATE: Used to modify existing data in a database.
# 4. DELETE: Used to remove data from a database.
# 5. CREATE: Used to create a new database or table.
# 6. DROP: Used to delete a database or table.
# 7. ALTER: Used to modify the structure of a database or table.

### database creation and management commands:

#create a database
CREATE DATABASE database_name;

# use a database
USE database_name;

# drop a database
DROP DATABASE database_name;

# Read only mode for a database
ALTER DATABASE database_name READ ONLY = 1;  // will not allow any changes to the database, but you can read.
// Can't be Droped too.

# removing read only mode for a database
ALTER DATABASE database_name READ ONLY = 0;  // will allow changes to the database.

### table creation and management commands:

# create a table
CREATE TABLE table_name (
    column1 datatype,
    column2 datatype,
    column3 datatype,m
    ...
);
example:
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    percentage DECIMAL(5,2),
    dob DATE
);


# Selecting all data from a table
SELECT * FROM table_name; //(* means all columns)

# Renaming a table
RENAME TABLE old_table_name TO new_table_name;

# DROP a table
DROP TABLE table_name;

# Adding a new column to a table
ALTER TABLE table_name 
ADD column_name datatype;
example:
ALTER TABLE students 
ADD email VARCHAR(100);

#altering a column in a table
ALTER TABLE table_name 
RENAME COLUMN old_column_name TO new_column_name;
example:
ALTER TABLE students 
RENAME COLUMN percentage TO grade;

# datatype modification
ALTER TABLE table_name 
MODIFY COLUMN column_name new_datatype;
example:
ALTER TABLE students 
MODIFY COLUMN grade DECIMAL(4,2);

# move a column to a specific position
ALTER TABLE table_name 
MODIFY COLUMN column_name datatype 
AFTER another_column_name; // BEFORE can also be used to move the column before another column.
example:
ALTER TABLE students
MODIFY COLUMN email VARCHAR(100)
AFTER name;

# Dropping a column from a table
ALTER TABLE table_name
DROP COLUMN column_name;
example:    
ALTER TABLE students
DROP COLUMN email;

### data manipulation commands:

# insert a row  into a table
INSERT INTO table_name 
VALUES (value1, value2, value3, ...);
example:
INSERT INTO students
VALUES (1, 'John Doe', 20, 85.50, '2003-01-15');
output:
id | name      | age | percentage | dob
---|-----------|-----|------------|------------
1  | John Doe  | 20  | 85.50      | 2003-01-15


# insert multiple rows into a table
INSERT INTO table_name
VALUES (value1, value2, value3, ...),
       (value1, value2, value3, ...),
       ...;
example:
INSERT INTO students
VALUES (1, 'John Doe', 20, 85.50, '2003-01-15'),
       (2, 'Jane Smith', 22, 90.00, '2001-05-10'),
       (3, 'Alice Johnson', 19, 78.25, '2004-03-20');


#  attach a row with a missing value to a table
INSERT INTO table_name (column1, column2, column3, ...)
VALUES (value1, value2, value3, ...);
example:
INSERT INTO students (id, name, age) // not missed data should be named here.
VALUES (4, 'Bob Brown', 21);


###  SELECT statement:

# for specific columns
SELECT column1, column2, ...
FROM table_name;
WHERE condition; // optional
example:
SELECT name, age
FROM students;
WHERE age > 20; // or WHERE percentage >= 85.00; // or WHERE age != 20; // or WHERE name IS NULL; (if data is missing)


### update and delete commands in tables:

# update a row in a table
UPDATE table_name
SET column1 = value1, column2 = value2, ...
WHERE condition; // optional // if no condition is provided, all rows will be updated.(same answer)
example:
UPDATE students
SET percentage = 88.00
WHERE id = 1; // for id no:1, the percentage will be updated to 88.00.

# delete a row from a table
DELETE FROM table_name
WHERE condition; // mandatory // if no condition is provided, all rows will be deleted.
example:
DELETE FROM students
WHERE id = 4; // for id no:4, the row will be deleted from the table.

### AUTOCOMMIT, COMMIT, and ROLLBACK:

# AUTOCOMMIT is a mode in which each SQL statement is treated as a transaction and is automatically committed after it is executed.
# By default, AUTOCOMMIT is enabled in MySQL.
example:
-- Enable AUTOCOMMIT
SET AUTOCOMMIT = OFF ;// you will need to manually commit the changes using the COMMIT command.

# COMMIT is a command used to save the changes made in a transaction to the database.
# When you execute a COMMIT command, all the changes made in the current transaction are permanently saved to the database.
example:
-- Commit the current transaction
COMMIT;

# ROLLBACK is a command used to undo the changes made in a transaction.
# When you execute a ROLLBACK command, all the changes made in the current transaction are undone, and the database is returned to its previous state.
example:
-- Rollback the current transaction
ROLLBACK;

### current date and time functions:

CREATE TABLE test (
    my_date DATE,
    my_time TIME,
    my_datetime DATETIME
);
INSERT INTO test (my_date, my_time, my_datetime)
VALUES (CURDATE(), CURTIME(), NOW()); // NOW() returns the current date and time in the format 'YYYY-MM-DD HH:MM:SS'.
SELECT * FROM test; // output:
my_date     | my_time  | my_datetime   
------------|----------|-------------------
2024-06-01  | 12:30:45 | 2024-06-01 12:30:45


DROP TABLE test; // to remove the test table after use.


### UNIQUE constraint:
# The UNIQUE constraint is used to ensure that all values in a column are unique.
# It prevents duplicate values from being inserted into the column.

CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    email VARCHAR(100) UNIQUE // email column will not allow duplicate values.
);
INSERT INTO employees (id, name, email)
VALUES (1, 'John Doe', 'john.doe@example.com');
INSERT INTO employees (id, name, email)
VALUES (2, 'Jane Smith', 'jane.smith@example.com');
-- This will cause an error because the email value is not unique
INSERT INTO employees (id, name, email)
VALUES (3, 'Alice Johnson', 'alice.johnson@example.com');

# if table already created and you want to add UNIQUE constraint to a column, you can use the following command:
ALTER TABLE employees
ADD CONSTRAINT
UNIQUE (email); // this will add UNIQUE constraint to the email column.

### NOT NULL constraint:

# The NOT NULL constraint is used to ensure that a column cannot have a NULL value.
# It prevents NULL values from being inserted into the column.

CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(50) ,
    price DECIMAL(10,2) NOT NULL // price column will not allow NULL values.
);
INSERT INTO products (id, name, price)
VALUES (1, 'Product A', 19.99);
 
 # Add a NOT NULL constraint to an existing column
ALTER TABLE products
MODIFY COLUMN name VARCHAR(50) NOT NULL; // this will add NOT NULL constraint to the name column.
// eventhough there is no value for the colum add 0 or empty string, it will not allow NULL values. 

### CHECK constraint:

# The CHECK constraint is used to ensure that all values in a column satisfy a specific condition.
# It allows you to specify a condition that must be met for the values in the column.

CREATE TABLE orders (
    id INT PRIMARY KEY,
    product_name VARCHAR(50),
    quantity INT ,
    CONSTRAINT chk_quantity CHECK (quantity > 0) // quantity column will only allow values greater than 0.
);

# Add a CHECK constraint to an existing column
ALTER TABLE orders
ADD CONSTRAINT chk_product_name CHECK (product_name != ''); // this will add a CHECK constraint to the product_name column to ensure that it cannot be an empty string.

# drop a constraint from a table
ALTER TABLE table_name
DROP CONSTRAINT constraint_name; // this will drop the specified constraint from the table.
example:
ALTER TABLE orders
DROP CONSTRAINT chk_quantity; // this will drop the chk_quantity constraint from the orders table.


// don't consider above examples.
### DEFAULT constraint:

# The DEFAULT constraint is used to provide a default value for a column when no value is specified during an insert operation.
INSERT INTO products
VALUES (2, 'Product B',0.00),
       (3, 'Product C', 0.00),
       (4, 'Product D', 0.00); // if price is not specified, it will default to 0.00.

# adding a DEFAULT constraint to a new table
CREATE TABLE customers (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    country VARCHAR(50) DEFAULT 'USA' // if country is not specified, it will default to 'USA'.
);

# Add a DEFAULT constraint to an existing column
ALTER TABLE customers
ALTER COLUMN country SET DEFAULT 'USA'; // this will add a DEFAULT constraint to the country column to set the default value to 'USA'.

example:
INSERT INTO customers (id, name)
VALUES (1, 'John Doe'); // country will default to 'USA' for this row.
output:
id | name      | country
---|-----------|---------
1  | John Doe  | USA



### PRIMARY KEY constraint:  (column must be unique and not null)
# The PRIMARY KEY constraint is used to uniquely identify each record in a table.


# creating a table with a PRIMARY KEY constraint
CREATE TABLE departments (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

# adding a PRIMARY KEY constraint to an existing column
ALTER TABLE departments
ADD PRIMARY KEY (id); // this will add a PRIMARY KEY constraint to the id column.

# drop a PRIMARY KEY constraint from a table
ALTER TABLE departments
DROP PRIMARY KEY; // this will drop the PRIMARY KEY constraint from the id column.



### AUTO_INCREMENT:
# The AUTO_INCREMENT attribute is used to automatically generate a unique value for a column (increments by 1 for each new row).
# will be a unique value for each row and is often used for primary key columns.

# creating a table with an AUTO_INCREMENT column
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

# inserting rows into a table with an AUTO_INCREMENT column
example:
INSERT INTO employees (name)
VALUES ('John Doe'), ('Jane Smith'), ('Alice Johnson'); // id will be automatically generated for each row.
output:
id | name
---|-----------
1  | John Doe
2  | Jane Smith
3  | Alice Johnson

# adding an AUTO_INCREMENT attribute to an existing column
ALTER TABLE employees
AUTO_INCREMENT = 100; // this will set the next AUTO_INCREMENT value to 100 for the id column.

# drop an AUTO_INCREMENT attribute from a column
ALTER TABLE employees
MODIFY COLUMN id INT; // this will remove the AUTO_INCREMENT attribute from the id column.


### FOREIGN KEY constraint:
# The FOREIGN KEY constraint is used to link between two tables.
# It ensures that the value in the foreign key column matches a value in the primary key column

Example ( with 2 tables ):

(Primary key / ------ / Foreign key)
transaction_id / amt / customer_id
100              / 100 / 1
200              / 200 / 3
300              / 300 / 2

(primary key / -------- / -------- )
customer_id / name / email
1           / John Doe / john.doe@example.com
2           / Jane Smith / jane.smith@example.com
3           / Alice Johnson / alice.johnson@example.com

#   creating tables with a FOREIGN KEY constraint
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL
);
INSERT INTO customers (name, email)
VALUES ('John Doe', 'john.doe@example.com'),
       ('Jane Smith', 'jane.smith@example.com'),
       ('Alice Johnson', 'alice.johnson@example.com');

CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    amt DECIMAL(10,2) NOT NULL,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) 
);
// this will create a transactions table with a FOREIGN KEY constraint on the customer_id column that references the customer_id column in the customers table.

# adding a FOREIGN KEY constraint to an existing column
ALTER TABLE transactions
ADD FOREIGN KEY (customer_id) REFERENCES customers(customer_id); 

# drop a FOREIGN KEY constraint from a table
ALTER TABLE transactions
DROP FOREIGN KEY customer_id;

# altering the name of a FOREIGN KEY constraint
ALTER TABLE transactions
DROP FOREIGN KEY customer_id,
ADD FOREIGN KEY (fk_customer_id) REFERENCES customers(customer_id); 



### JOIN operations:
# JOIN operations are used to combine rows from two or more tables based on a related column between them.

#example of JOIN operation with two tables (customers and transactions):(output formate)
transaction_id | amt  | customer_id                        customer_id | name         | email
---------------|------|------------------                -------------|--------------|----------------------
100            | 100.00 | 1                             1           | John Doe     | john.doe@example.com
200            | 200.00 | 3                             2           | Jane Smith   | jane.smith@example.com
300            | 300.00 | 2                             3           | Alice Johnson| alice.johnson@example.com

// so the output of the JOIN operation will be:
transaction_id | amt  | customer_id | name         | email
---------------|------|-------------|--------------|----------------------
100            | 100.00 | 1           | John Doe     | john.doe@example.com
200            | 200.00 | 3           | Alice Johnson| alice.johnson@example.com 
300            | 300.00 | 2           | Jane Smith   | jane.smith@example.com

# INNER JOIN: returns only the rows that have matching values in both tables.
# LEFT JOIN : returns all the rows from the left table and the matching rows from the right table. If there is no match, NULL values are returned for columns from the right table.
# RIGHT JOIN : returns all the rows from the right table and the matching rows from the left table. If there is no match, NULL values are returned for columns from the left table.

# example of JOIN operation:
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
);
INSERT INTO customers (name)
VALUES ('John Doe'), ('Jane Smith'), ('Alice Johnson');



CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    amt DECIMAL(10,2) NOT NULL,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
ALTER TABLE transactions
AUTO_INCREMENT = 100; // setting the next AUTO_INCREMENT value to 100 for the transaction_id column.

INSERT INTO transactions (amt, customer_id)
VALUES (100.00, 1), (200.00, 3), (300.00, 2); // inserting rows into the transactions table.

# INNER JOIN
SELECT
FROM transactions INNER JOIN customers
ON transactions.customer_id = customers.customer_id; // this will return only the rows that have matching values in both tables.

output:
transaction_id | amt  | customer_id | name         
---------------|------|-------------|--------------
100            | 100.00 | 1           | John Doe   
200            | 200.00 | 3           | Alice Johnson
300            | 300.00 | 2           | Jane Smith


# LEFT JOIN (all values from the left table and matching values from the right table)
SELECT
FROM transactions LEFT JOIN customers
ON transactions.customer_id = customers.customer_id; // this will return all the rows from the transactions table and the matching rows from the customers table.


# RIGHT JOIN (all values from the right table and matching values from the left table)
SELECT
FROM transactions RIGHT JOIN customers
ON transactions.customer_id = customers.customer_id; // this will return all the rows from the customers table and the matching rows from the transactions table.


### FUNCTIONS:
# stored programms that can be used to perform specific tasks in a database.

# COUNT(): returns the number of rows in a table or the number of non-NULL values in a column.
SELECT COUNT(amount) as "today transactions"
FROM transactions; // this will return the number of non-NULL values in the amount column of the transactions table.
output:
today transactions
------------------
3

# MAX(): returns the maximum value in a column.
SELECT MAX(amt) as "highest transaction"
FROM transactions; // this will return the maximum value in the amt column of the transactions table.
output:
highest transaction
-------------------
300.00

# MIN(): returns the minimum value in a column.
SELECT MIN(amt) as "lowest transaction"
FROM transactions; // this will return the minimum value in the amt column of the transactions table.
output:
lowest transaction
------------------
100.00

# AVG(): returns the average value of a column.
SELECT AVG(amt) as "average transaction"
FROM transactions; // this will return the average value of the amt column of the transactions table.
output:
average transaction
-------------------
200.00

# SUM(): returns the total sum of a column.
SELECT SUM(amt) as "total transactions"
FROM transactions; // this will return the total sum of the amt column of the transactions table.
output:
total transactions
------------------
600.00

# CONCAT(): used to concatenate two or more strings together.
SELECT CONCAT(name, ' - ', email) as "customer info"
FROM customers; // this will concatenate the name and email columns of the customers table with a separator
output:
customer info
----------------------
John Doe - john.doe@example.com
Jane Smith - jane.smith@example.com
Alice Johnson - alice.johnson@example.com


### LOGICAL OPERATORS:
# Logical operators are used to combine multiple conditions in a SQL query.
# AND: returns true if both conditions are true.
# OR: returns true if at least one of the conditions is true.
# NOT: returns true if the condition is false.
# BETWEEN: returns true if a value is within a specified range.
# IN: returns true if a value matches any value in a list.

# example of logical operators:
# AND operator
SELECT *
FROM transactions
WHERE amt > 150 AND customer_id = 2; // this will return the rows where the amount is greater than 150 and the customer_id is 2.
output:
transaction_id | amt  | customer_id
---------------|------|-------------
300            | 300.00 | 2

# OR operator
SELECT *
FROM transactions
WHERE amt > 150 OR customer_id = 1; // this will return the rows where the amount is greater than 150 or the customer_id is 1.
output:
transaction_id | amt  | customer_id
---------------|------|-------------
100            | 100.00 | 1
200            | 200.00 | 3
300            | 300.00 | 2

# NOT operator
SELECT *
FROM transactions
WHERE NOT (amt > 150); // this will return the rows where the amount is not greater than 150.
output:
transaction_id | amt  | customer_id
---------------|------|-------------
100            | 100.00 | 1

# BETWEEN operator
SELECT *
FROM transactions
WHERE amt BETWEEN 150 AND 250; // this will return the rows where the amount is between 150 and 250.
output:
transaction_id | amt  | customer_id
---------------|------|-------------
200            | 200.00 | 3

# IN operator
SELECT *
FROM transactions
WHERE customer_id IN (1, 3); // this will return the rows where the customer_id is either 1 or 3.
output:
transaction_id | amt  | customer_id
---------------|------|-------------
100            | 100.00 | 1
200            | 200.00 | 3


### WILDCARDS:
# Wildcards are used in SQL to search for patterns in data.
# used to substitute one or more characters in a string .
# The most commonly used wildcards are:
# %: represents zero or more characters.
# _: represents a single character.

# using % wildcard
SELECT *
FROM customers
WHERE name LIKE 'J%'; // this will return the rows where the name starts with 'J'.

# using _ wildcard part 1
SELECT *
FROM customers
WHERE name LIKE 'J_n'; // this will return the rows where the name starts with 'J', followed by any single character, and ends with 'n'.

# using _ wildcard part 2
SELECT *
FROM customers
WHERE name LIKE 'J_h_'; // this will return the rows where the name starts with 'J', followed by any single character, then 'h', and then any single character.

# using both % and _ wildcards
SELECT *
FROM customers
WHERE name LIKE '_o%'; // this will return the rows where the name has 'o' as the second character and can have any characters before and after it.
output:
customer_id | name         | email
-------------|--------------|----------------------
1           | John Doe     | john.doe@example.com


### ORDER BY clause:
# The ORDER BY clause is used to sort the result set of a SQL query by one or more columns.
# By default, the ORDER BY clause sorts the result in ascending order (ASC). To sort in descending order (DESC).

# example of ORDER BY clause:
SELECT *
FROM transactions
ORDER BY amt ASC; // this will sort the result set by the amount in ascending order.

SELECT *
FROM transactions
ORDER BY amt DESC; // this will sort the result set by the amount in descending order.

# you can also sort by multiple columns. For example, to sort by amount in ascending order and then by customer_id in descending order:
SELECT *
FROM transactions
ORDER BY amt ASC, customer_id DESC; // this will sort the result set by amount in ascending order and then by customer_id in descending order.

// if two values have same amount, then they will be sorted by customer_id in descending order.


### LIMIT clause: ( Best for large datasets )
# The LIMIT clause is used to specify the maximum number of rows to return in a result set.

# example of LIMIT clause:
SELECT *
FROM transactions
LIMIT 5; // this will return only the first 5 rows of the result set.

# you can also use OFFSET to specify the number of rows to skip before starting to return rows. 
SELECT *
FROM transactions
LIMIT 5 OFFSET 10; // this will skip the first 10 rows and return the next 5 rows of the result set.

### UNION operator:
# The UNION operator is used to combine the result sets of two or more SELECT statements.
# The SELECT statements must have the same number of columns and the columns must have compatible data types

# creating two tables with the same structure

CREATE TABLE income (
    income_name VARCHAR(50),
    amount DECIMAL(10,2)
);
INSERT INTO income (income_name, amount)
VALUES ('orders', 600.00), ('investments', 200.00);

CREATE TABLE expenses (
    expense_name VARCHAR(50),
    amount DECIMAL(10,2)
);
INSERT INTO expenses (expense_name, amount)
VALUES ('rent', 300.00), ('salaries', 400.00);

output of income table:
income_name | amount
------------|------
orders      | 600.00
investments | 200.00

output of expenses table:
expense_name | amount
-------------|------
rent         | 300.00
salaries     | 400.00


# using UNION operator to combine the result sets of two SELECT statements
SELECT * FROM income
UNION
SELECT * FROM expenses; // this will combine the result sets of the income and expenses tables and return a single result set with all the rows from both tables.

output:
income_name | amount
------------|------
orders      | 600.00
investments | 200.00
rent         | 300.00
salaries     | 400.00


# if both columns doesn't have same number of columns .
SELECT income_name FROM income
UNION
SELECT expense_name FROM expenses; // this will combine the result sets of the income and expenses tables based on the income_name and expense_name columns and return a single result set with all the rows from both tables.

output:
income_name
------------
orders
investments
rent
salaries

// it doesn't allow duplicate values in the result set. 

// for example ,
both income_name and expense_name have a value 'rent' in their respective tables, 
then the result set will only include one 'rent' value, not both.


### SELF JOIN:
# A self join is a join that is used to join a table to itself.

# example of self join:
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(100),
    manager_id INT,
    FOREIGN KEY (manager_id) REFERENCES employees(employee_id)
);
INSERT INTO employees (employee_id, name, manager_id)
VALUES (1, 'John Doe', NULL), // John Doe is the manager of the company 
         (2, 'Jane Smith', 1), // Jane Smith is managed by John Doe
         (3, 'Alice Johnson', 1), // Alice Johnson is managed by John Doe
         (4, 'Bob Brown', 2); // Bob Brown is managed by Jane Smith

UPDATE employees
SET manager_id = 1
WHERE employee_id = 4; // Bob Brown is now managed by John Doe instead of Jane Smith.

# using inner Join to perform a self join
SELECT manager_id, e1.name AS employee_name, e2.name AS manager_name
FROM employees AS e1
INNER JOIN employees AS e2
ON e1.manager_id = e2.employee_id; // this will join the employees table to itself based on the manager_id and employee_id columns

output:
manager_id | employee_name | manager_name
-----------|---------------|-------------
1          | Jane Smith    | John Doe
1          | Alice Johnson | John Doe


### VIEW: ( temporary table )
# A view is a virtual table that is based on the result set of a SELECT statement.

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    hourly_pay DECIMAL(10,2),
    job_title VARCHAR(50),
    hire_date DATE,
    supervisor_id INT
);

INSERT INTO employees 
VALUES (1, 'John', 'Doe', 15.00, 'Manager', '2020-01-01', NULL),
       (2, 'Jane', 'Smith', 12.00, 'Developer', '2021-06-15', 1),
       (3, 'Alice', 'Johnson', 10.00, 'Designer', '2022-03-20', 1),
       (4, 'Bob', 'Brown', 8.00, 'Intern', '2023-01-10', 2);

CREATE VIEW employee_view AS
SELECT first_name, last_name
FROM employees
ORDER BY last_name ASC; 

output of employee_view:
first_name | last_name
-----------|----------
Alice      | Johnson
Bob        | Brown
John       | Doe
Jane       | Smith 

# selecting a existing column using view
CREATE VIEW employee_pay AS
SELECT hourly_pay
FROM employees

output of employee_pay:
hourly_pay
15.00
12.00
10.00
8.00


### INDEX:
# INDEX are used to find values within a specific column more quickly.
# MySQL normally searches sequentially through column
# the longer the column, the more time it takes to search for a value.
# UPDATE takes more time , SELECT takes less time.

# creating an index on the name column of the employees table
CREATE INDEX last_name_idx 
ON customers (last_name); 
SHOW INDEX FROM customers; // this will show the indexes on the customers table, including the last_name_idx index.

# with conditions
SELECT *
FROM customers
WHERE last_name = 'Smith'; // this will use the last_name_idx index to quickly find the rows where the last_name is 'Smith'.

# DROP an index from a table
ALTER TABLE customers
DROP INDEX last_name_idx
SHOW INDEX FROM customers; // this will show the indexes on the customers table, and the last_name_idx index will be removed.



### SUBQUERIES:
# A subquery is a query that is nested inside another query.
# Subqueries can be used in various clauses of a SQL statement, such as the SELECT, FROM, WHERE, and HAVING clauses.

# AVG() function with a subquery
SELECT first_name, last_name, hourly_pay,
FROM employees
WHERE hourly_pay > (SELECT AVG(hourly_pay) FROM employees);
output:
first_name | last_name | hourly_pay
-----------|-----------|-----------
John       | Doe       | 15.00
Jane       | Smith     | 12.00

# subquery in the FROM clause
SELECT customer_id
FROM transactions
WHERE customer_id IS NOT NULL;

# a bigger one
SELECT first_name,last_name
FROM customers
WHERE customer_id NOT IN
(SELECT DISTINCT customer_id
FROM transactions
WHERE customer_id IS NOT NULL); 
// this will return the first_name and last_name of customers who have not made any transactions.


### GROUP BY clause:
# The GROUP BY clause is used to group rows that have the same values in specified columns into summary rows,
# like "find the number of customers in each country".

# example of GROUP BY clause:
table: Transactions
transaction_id | amt  | customer_id / order_date
---------------|------|-------------|-----------
1000           | 100.00 | 3          | 2024-01-01
1001           | 200.00 | 2          | 2024-01-15
1002           | 150.00 | 3          | 2024-01-01
1003           | 300.00 | 1          | 2024-01-15
1004           | 250.00 | 2          | 2024-01-01
1005           | 350.00 | 1          | 2024-01-15

using order_date:

sum:
SELECT SUM(amt),order_date
FROM transactions
GROUP BY order_date; // this will return the total amount for each order_date in the transactions table.

output:
order_date  | SUM(amt)
------------|---------
2024-01-01  | 500.00
2024-01-15  | 550.00

max:
SELECT MAX(amt),order_date
FROM transactions
GROUP BY order_date; // this will return the maximum amount for each order_date in the transactions table.

output:
order_date  | MAX(amt)
------------|---------
2024-01-01  | 250.00
2024-01-15  | 350.00

avg:
SELECT AVG(amt),order_date
FROM transactions
GROUP BY order_date; // this will return the average amount for each order_date in the transactions table.

output:
order_date  | AVG(amt)
------------|---------
2024-01-01  | 166.67
2024-01-15  | 275.00


using customer_id:

sum:
SELECT SUM(amt),customer_id
FROM transactions
GROUP BY customer_id; // this will return the total amount for each customer_id in the transactions table.

output:
customer_id | SUM(amt)
------------|---------
1           | 650.00
2           | 450.00

count:
SELECT COUNT(amt),customer_id
FROM transactions
GROUP BY customer_id; // this will return the number of transactions for each customer_id in the transactions table.
WHERE COUNT(amt) > 1 AND customer_id IS NOT NULL; // this will return only the customer_id with more than 1 transactions and not null.

output:
customer_id | COUNT(amt)
------------|---------
1           | 2
3           | 2


### ROLLUP:
# The ROLLUP operator is extension of the GROUP BY clause that allows you to generate subtotals and grand totals in the result set.
# produces another row as grand total.

# example of ROLLUP operator:
SELECT SUM(amt), order_date
FROM transactions
GROUP BY order_date WITH ROLLUP; // this will return the total amount for each order_date in the transactions table, along with a grand total for all order_dates.

output:
order_date  | SUM(amt)
------------|---------
2024-01-01  | 500.00
2024-01-15  | 550.00
NULL        | 1050.00 // this is the grand total for all order_dates.

#another example of ROLLUP operator:
SELECT COUNT(transaction_id) AS "no.of orders", customer_id
FROM transactions
GROUP BY customer_id WITH ROLLUP; // this will return the number of transactions for each customer_id in the transactions table, along with a grand total for all customer_ids.

output:
customer_id | no.of orders
------------|-------------
1           | 2
2           | 2
3           | 2
NULL        | 6 // this is the grand total for all customer_ids.


### ON DELETE (if a fk is deleted in one table it shows NULL in other table(SET NULL) or deletes the row(CASCADE) in the other table):

# ON DELETE SET NULL: when a foreign key(fk) is deleted, replace fk with NULL.
# ON DELETE CASCADE: when a foreign key(fk) is deleted, delete row.

# As we use fk , so there must exist 2 tables with a relationship between them.In our case they were customers and transactions tables.
# So, we need to add ON DELETE SET NULL and ON DELETE CASCADE at the time of creating the transactions table.

# creating a table with ON DELETE SET NULL
CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    amt DECIMAL(10,2) NOT NULL,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    ON DELETE SET NULL
);

# creating a table with ON DELETE CASCADE
CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    amt DECIMAL(10,2) NOT NULL,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    ON DELETE CASCADE
);

# existing table with ON DELETE SET NULL
ALTER TABLE transactions
DROP FOREIGN KEY customer_id,

ALTER TABLE transactions
ADD FOREIGN KEY (customer_id) 
REFERENCES customers(customer_id)
ON DELETE SET NULL; // this will set the customer_id to NULL in the transactions table when a customer is deleted from the customers table.



### Triggers: (when an even happens ,do something) ex.(INSERT, UPDATE, DELETE) check data,handels error,auditing tables.
# A trigger is a database object that is automatically executed or fired when certain events occur in the database.

## in simple words, if there are columns (hourly pay and salary) if hourly pay of a single employee is altered, his salary column will
## also be altered by the trigger.

# example
// adding a new column salary to the employees table
ALTER TABLE employees
ADD COLUMN salary DECIMAL(10,2) AFTER hourly_pay; // this will add a new column salary to the employees table.

// updating the salary column based on the hourly_pay column 
UPDATE employees
SET salary = hourly_pay * 40 * 52; // 40 hours per week and 52 weeks per year.

// creating a trigger to automatically update the salary column when the hourly_pay column is updated
CREATE TRIGGER before_hourly_pay_update
BEFORE UPDATE ON employees
FOR EACH ROW
SET NEW.salary = (NEW.hourly_pay * 40 * 52) ; // this will create a trigger that automatically updates the salary column based on the hourly_pay column whenever the hourly_pay column is updated.

// use "SHOW TRIGGERS;" to see the triggers in the database.

// now, if we update the hourly_pay column for an employee, the salary column will be automatically updated by the trigger.
UPDATE employees
SET hourly_pay = 20.00
WHERE employee_id = 2; 

output:
employee_id | first_name | last_name | hourly_pay | salary | job_title  | hire_date  | supervisor_id 
------------|------------|-----------|------------|--------|------------|------------|----------------
1           | John       | Doe       | 15.00      | 31200.00| Manager    | 2020-01-01 | NULL
2           | Jane       | Smith     | 20.00      | 41600.00| Developer  | 2021-06-15 | 1
3           | Alice      | Johnson   | 10.00      | 20800.00| Designer   | 2022-03-20 | 1
4           | Bob        | Brown     | 8.00       | 16640.00| Intern     | 2023-01-10 | 2

// inserting a new employee after the trigger is created (the trigger is created even before the new one came)
INSERT INTO employees
VALUES (5, 'Charlie', 'Davis', 18.00, NULL,'Janitor', '2024-01-01', 1); // the salary column is NULL.

output:
employee_id | first_name | last_name | hourly_pay | salary  | job_title  | hire_date  | supervisor_id
------------|------------|-----------|------------|---------|------------|------------|----------------
1           | John       | Doe       | 15.00      | 31200.00| Manager    | 2020-01-01 | NULL
2           | Jane       | Smith     | 20.00      | 41600.00| Developer  | 2021-06-15 | 1
3           | Alice      | Johnson   | 10.00      | 20800.00| Designer   | 2022-03-20 | 1
4           | Bob        | Brown     | 8.00       | 16640.00| Intern     | 2023-01-10 | 2
5           | Charlie    | Davis     | 18.00      | NULL    | Janitor    | 2024-01-01 | 1
// it is a NULL , because we use BEFORE UPDATE trigger, so the trigger is not executed when a new row is inserted .

//if we use INSERT instead of BEFORE UPDATE in the trigger, then the salary column will be automatically updated when a new row is inserted.
CREATE TRIGGER after_employee_insert
AFTER INSERT ON employees
FOR EACH ROW
SET NEW.salary = (NEW.hourly_pay * 40 * 52);

output:
employee_id | first_name | last_name | hourly_pay | salary  | job_title  | hire_date  | supervisor_id
------------|------------|-----------|------------|---------|------------|------------|----------------
1           | John       | Doe       | 15.00      | 31200.00| Manager    | 2020-01-01 | NULL
2           | Jane       | Smith     | 20.00      | 41600.00| Developer  | 2021-06-15 | 1
3           | Alice      | Johnson   | 10.00      | 20800.00| Designer   | 2022-03-20 | 1
4           | Bob        | Brown     | 8.00       | 16640.00| Intern     | 2023-01-10 | 2
5           | Charlie    | Davis     | 18.00      | 37440.00| Janitor    | 2024-01-01 | 1







-----------------------------------------X----------------------------------------------

# END OF SQL BASICS

"""
