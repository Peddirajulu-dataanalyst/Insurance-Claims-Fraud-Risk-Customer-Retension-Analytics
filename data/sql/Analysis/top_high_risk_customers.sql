SELECT
    customer_id,
    risk_score,
    risk_segment
FROM customer_features
ORDER BY risk_score DESC
LIMIT 100;


