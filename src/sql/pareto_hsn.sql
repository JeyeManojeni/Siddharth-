WITH hsn_totals AS (
    SELECT
        hsn_code,
        SUM(total_value_inr) AS total_value_inr
    FROM shipments
    GROUP BY hsn_code
),
sorted_hsn AS (
    SELECT
        hsn_code,
        total_value_inr,
        total_value_inr * 1.0 / SUM(total_value_inr) OVER () AS share_of_total,
        SUM(total_value_inr) OVER (ORDER BY total_value_inr DESC) * 1.0 / SUM(total_value_inr) OVER () AS cumulative_share
    FROM hsn_totals
    ORDER BY total_value_inr DESC
)
SELECT * FROM sorted_hsn LIMIT 25;