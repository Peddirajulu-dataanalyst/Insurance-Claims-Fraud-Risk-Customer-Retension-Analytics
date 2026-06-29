CREATE VIEW insurance_analytics.customer_lifetime_value AS
SELECT
    customer_id,
    total_premium_paid,
    approved_claim_amount,
    (total_premium_paid - approved_claim_amount) AS customer_profit
FROM insurance_analytics.customer_features
ORDER BY customer_profit DESC;
