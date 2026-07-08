SELECT
    COUNT(*) missed_payments,
    ROUND(
        SUM(premium_paid),
        2
    ) lost_revenue
FROM payments
WHERE payment_status='Missed';

