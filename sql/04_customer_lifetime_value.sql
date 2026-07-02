SELECT
    c.customer_id,
    c.customer_name,
    c.state,
    COUNT(o.order_id) AS total_orders,
    ROUND(SUM(o.order_amount), 2) AS customer_lifetime_value,
    ROUND(AVG(o.order_amount), 2) AS average_order_value,
    MIN(o.order_date) AS first_purchase_date,
    MAX(o.order_date) AS last_purchase_date
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_status = 'Delivered'
GROUP BY c.customer_id, c.customer_name, c.state
ORDER BY customer_lifetime_value DESC;