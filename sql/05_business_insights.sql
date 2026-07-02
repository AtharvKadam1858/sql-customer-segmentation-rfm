WITH customer_summary AS (
    SELECT
        c.customer_id,
        c.customer_name,
        c.state,
        COUNT(o.order_id) AS total_orders,
        CAST(julianday('now') - julianday(MAX(o.order_date)) AS INTEGER) AS recency_days,
        SUM(o.order_amount) AS total_spend
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'Delivered'
    GROUP BY c.customer_id, c.customer_name, c.state
)
SELECT
    COUNT(*) AS active_customers,
    ROUND(SUM(total_spend), 2) AS total_revenue,
    ROUND(AVG(total_spend), 2) AS average_customer_value,
    ROUND(AVG(total_orders), 2) AS average_orders_per_customer
FROM customer_summary;

SELECT
    state,
    COUNT(*) AS customers,
    ROUND(SUM(total_spend), 2) AS revenue
FROM (
    SELECT
        c.customer_id,
        c.state,
        SUM(o.order_amount) AS total_spend
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'Delivered'
    GROUP BY c.customer_id, c.state
)
GROUP BY state
ORDER BY revenue DESC;