SELECT
    claim_type,
    ROUND(AVG(settlement_days),2)
    AS avg_settlement_days
FROM claims
GROUP BY claim_type;