CREATE VIEW executive_summary AS
SELECT
    (SELECT COUNT(*) FROM customers) AS total_customers,
    (SELECT COUNT(*) FROM policies) AS total_policies,
    (SELECT COUNT(*) FROM claims) AS total_claims,
    (SELECT ROUND(SUM(premium_amount),2)
     FROM policies) AS total_premium_revenue,
    (SELECT ROUND(SUM(approved_amount),2)
     FROM claims) AS total_claim_paid;
     
    
