SELECT
    customer_id,
    SUM(total_premium_paid) AS revenue
FROM insurance_analytics.customer_features
GROUP BY customer_id;
