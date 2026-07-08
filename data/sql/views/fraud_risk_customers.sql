CREATE VIEW fraud_risk_customers AS
SELECT
    customer_id,
    fraud_count,
    risk_score
FROM customer_features
WHERE fraud_count > 0
ORDER BY fraud_count DESC;

