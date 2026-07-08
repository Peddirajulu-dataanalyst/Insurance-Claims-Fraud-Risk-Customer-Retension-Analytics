SHOW VARIABLES LIKE "secure_file_priv";

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/clean_customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/clean_policies.csv'
INTO TABLE policies
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/clean_claims.csv'
INTO TABLE claims
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA LOCAL INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/clean_payments.csv'
INTO TABLE payments
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/customer_features.csv'
INTO TABLE customer_features
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;	

# Data validation steps

SELECT COUNT(*) FROM customers;
SELECT COUNT(*) FROM policies;
SELECT COUNT(*) FROM claims;
SELECT COUNT(*) FROM payments;
SELECT COUNT(*) FROM customer_features;

# Relationship validation steps

SELECT COUNT(*)
FROM policies p
LEFT JOIN customers c
ON p.customer_id = c.customer_id
WHERE c.customer_id IS NULL;

SELECT COUNT(*)
FROM claims c
LEFT JOIN policies p
ON c.policy_id = p.policy_id
WHERE p.policy_id IS NULL;

SELECT COUNT(*)
FROM payments p
LEFT JOIN policies pol
ON p.policy_id = pol.policy_id
WHERE pol.policy_id IS NULL;