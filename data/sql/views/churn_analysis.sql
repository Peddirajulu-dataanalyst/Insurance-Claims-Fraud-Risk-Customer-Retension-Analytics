CREATE VIEW churn_analysis AS
SELECT
    churn_risk,
    COUNT(*) customers
FROM customer_features
GROUP BY churn_risk;
