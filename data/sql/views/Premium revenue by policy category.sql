CREATE VIEW premium_by_policy AS
SELECT
    policy_category,
    COUNT(policy_id) AS total_policies,
    ROUND(SUM(premium_amount),2) AS premium_revenue,
    ROUND(avg(premium_amount),2) AS avg_premium_revenue
FROM policies
GROUP BY policy_category
ORDER BY premium_revenue DESC;