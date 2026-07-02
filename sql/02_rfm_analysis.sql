WITH rfm AS (
    SELECT
        c.customer_id,
        c.customer_name,
        c.city,
        c.state,
        CAST(julianday('now') - julianday(MAX(o.order_date)) AS INTEGER) AS recency_days,
        COUNT(o.order_id) AS frequency,
        ROUND(SUM(o.order_amount), 2) AS monetary_value
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'Delivered'
    GROUP BY c.customer_id, c.customer_name, c.city, c.state
)
SELECT *
FROM rfm
ORDER BY monetary_value DESC;