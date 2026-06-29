CREATE VIEW fraud_analysis AS
SELECT
    claim_type,
    COUNT(*) AS fraud_claims
FROM claims
WHERE fraud_flag='YES'
GROUP BY claim_type
ORDER BY fraud_claims DESC;