CREATE VIEW risk_segment_analysis AS
SELECT
    risk_segment,
    round(avg(credit_score),0) AS avg_credit_score
FROM customer_features
GROUP BY risk_segment;