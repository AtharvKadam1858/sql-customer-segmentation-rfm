WITH rfm AS (
    SELECT
        c.customer_id,
        c.customer_name,
        c.state,
        CAST(julianday('now') - julianday(MAX(o.order_date)) AS INTEGER) AS recency_days,
        COUNT(o.order_id) AS frequency,
        SUM(o.order_amount) AS monetary_value
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'Delivered'
    GROUP BY c.customer_id, c.customer_name, c.state
),
segments AS (
    SELECT
        *,
        CASE
            WHEN recency_days <= 60 AND frequency >= 5 AND monetary_value >= 200000 THEN 'VIP Customer'
            WHEN recency_days <= 90 AND frequency >= 3 THEN 'Loyal Customer'
            WHEN recency_days > 180 AND frequency >= 3 THEN 'At Risk Customer'
            WHEN recency_days > 365 THEN 'Lost Customer'
            ELSE 'Regular Customer'
        END AS customer_segment
    FROM rfm
)
SELECT *
FROM segments
ORDER BY monetary_value DESC;