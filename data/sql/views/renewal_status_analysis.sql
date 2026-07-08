CREATE VIEW renewal_analysis AS
SELECT
    renewal_status,
    COUNT(*) AS total_policies,
    ROUND(
        (COUNT(*) * 1.0) / (SELECT COUNT(*) FROM insurance_analytics.policies),
        2
    ) AS renewal_rate
FROM policies
GROUP BY renewal_status;

