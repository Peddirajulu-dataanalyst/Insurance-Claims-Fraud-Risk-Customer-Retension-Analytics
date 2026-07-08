CREATE VIEW top_high_risk_customers AS
SELECT
    customer_id,
    risk_score,
    risk_segment
FROM customer_features
ORDER BY risk_score DESC
LIMIT 100;


