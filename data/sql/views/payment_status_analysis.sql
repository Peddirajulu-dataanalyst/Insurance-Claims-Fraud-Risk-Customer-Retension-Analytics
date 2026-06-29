CREATE VIEW payment_status_analysis AS
SELECT
    payment_status,
    COUNT(*) total_payments
FROM payments
GROUP BY payment_status;


