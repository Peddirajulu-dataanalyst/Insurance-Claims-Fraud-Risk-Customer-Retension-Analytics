CREATE VIEW premium_segment_analysis AS
SELECT
    premium_segment,
    COUNT(*) customers,
    ROUND(
        SUM(total_premium_paid),
        2
    ) revenue
FROM customer_features
GROUP BY premium_segment;

