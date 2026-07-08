CREATE VIEW claim_status_analysis AS
SELECT
    claim_status,
    COUNT(*) AS total_claims,
    ROUND((COUNT(*) * 100.0) / (SELECT COUNT(*) FROM clean_claims), 2) AS percentage
FROM claims
GROUP BY claim_status;
