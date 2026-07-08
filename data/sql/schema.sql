CREATE DATABASE insurance_analytics;
USE insurance_analytics;

# customers table

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(150),
    age INT,
    gender VARCHAR(20),
    city VARCHAR(100),
    income DECIMAL(12,2),
    occupation VARCHAR(100),
    policy_type VARCHAR(100),
    policy_status VARCHAR(50),
    credit_score INT,
    marital_status VARCHAR(50),
    registration_date DATE
);

# policies table

CREATE TABLE policies (
    policy_id INT PRIMARY KEY,
    customer_id INT,
    policy_category VARCHAR(100),
    premium_amount DECIMAL(12,2),
    coverage_amount DECIMAL(15,2),
    policy_term VARCHAR(50),
    renewal_status VARCHAR(50),
    agent_id INT,
    start_date DATE,
    end_date DATE,

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
);

# claims table

CREATE TABLE claims (
    claim_id INT PRIMARY KEY,
    customer_id INT,
    policy_id INT,
    claim_date DATE,
    claim_amount DECIMAL(15,2),
    approved_amount DECIMAL(15,2),
    claim_status VARCHAR(50),
    fraud_flag VARCHAR(10),
    settlement_days INT,
    claim_type VARCHAR(100),

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id),

    FOREIGN KEY (policy_id)
    REFERENCES policies(policy_id)
);

# payments table

CREATE TABLE payments (
    payment_id INT PRIMARY KEY,
    customer_id INT,
    policy_id INT,
    payment_date DATE,
    premium_paid DECIMAL(15,2),
    payment_status VARCHAR(50),
    late_days INT,
    payment_method VARCHAR(100),
    churn_flag VARCHAR(20),

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id),

    FOREIGN KEY (policy_id)
    REFERENCES policies(policy_id)
);

# customer features table

CREATE TABLE customer_features (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(150),
    age INT,
    gender VARCHAR(20),
    city VARCHAR(100),
    income DECIMAL(12,2),
    occupation VARCHAR(100),
    policy_type VARCHAR(100),
    policy_status VARCHAR(50),
    credit_score INT,
    marital_status VARCHAR(50),
    registration_date DATE,
    total_premium_paid DECIMAL(15,2),
    total_claims INT,
    total_claim_amount DECIMAL(15,2),
    approved_claim_amount DECIMAL(15,2),
    claim_frequency INT,
    fraud_count INT,
    late_payment_count INT,
    missed_payment_count INT,
    risk_score INT,
    risk_segment VARCHAR(50),
    premium_segment VARCHAR(50),
    churn_risk VARCHAR(50)
);