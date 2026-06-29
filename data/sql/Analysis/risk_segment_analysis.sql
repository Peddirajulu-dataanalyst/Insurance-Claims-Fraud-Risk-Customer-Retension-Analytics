SELECT
    risk_segment,
    COUNT(*) customers
FROM customer_features
GROUP BY risk_segment;

