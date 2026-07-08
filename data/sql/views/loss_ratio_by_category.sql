CREATE VIEW insurance_analytics.loss_ratio_by_category AS
WITH premium_totals AS (
    SELECT 
        policy_category,
        SUM(premium_amount) AS total_premium
    FROM insurance_analytics.policies
    GROUP BY policy_category
),
claim_totals AS (
    SELECT 
        p.policy_category,
        SUM(c.approved_amount) AS total_approved
    FROM insurance_analytics.policies p
    LEFT JOIN insurance_analytics.claims c
        ON p.policy_id = c.policy_id
    GROUP BY p.policy_category
)
SELECT 
    c.policy_category,
    c.total_approved,
    p.total_premium,
    (c.total_approved / p.total_premium) AS loss_ratio
FROM claim_totals c
JOIN premium_totals p
    ON c.policy_category = p.policy_category;

