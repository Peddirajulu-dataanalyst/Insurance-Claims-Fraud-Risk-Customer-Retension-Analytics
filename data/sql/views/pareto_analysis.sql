CREATE VIEW customer_revenue AS
SELECT
    customer_id,
    SUM(total_premium_paid)
    AS revenue
FROM customer_features
GROUP BY customer_id;