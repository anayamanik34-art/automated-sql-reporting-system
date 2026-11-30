SELECT DATE_TRUNC('month', o.ordered_at)::date AS month,
       COUNT(DISTINCT o.order_id) AS orders,
       SUM(oi.quantity) AS units_sold,
       ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount_pct / 100)), 2) AS gross_revenue,
       ROUND(
           SUM(oi.quantity * oi.unit_price * (1 - oi.discount_pct / 100))
           / NULLIF(COUNT(DISTINCT o.order_id), 0),
           2
       ) AS average_order_value
FROM reporting.orders AS o
JOIN reporting.order_items AS oi ON oi.order_id = o.order_id
WHERE o.status = 'completed'
GROUP BY 1
ORDER BY 1;