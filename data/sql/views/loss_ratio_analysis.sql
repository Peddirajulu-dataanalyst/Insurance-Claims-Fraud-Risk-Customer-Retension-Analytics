CREATE VIEW loss_ratio_analysis AS
SELECT
(
    SELECT SUM(approved_amount)
    FROM claims
)
/
(
    SELECT SUM(premium_amount)
    FROM policies
)
AS loss_ratio;
