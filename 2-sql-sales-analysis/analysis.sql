-- 1. How much does each region sell, and what share of the total is it?
-- Finding: South leads with 27% and West trails with 22.5%. No region dominates, so growth has to come from all four.
SELECT region,
       SUM(quantity * unit_price) AS revenue,
       ROUND(100.0 * SUM(quantity * unit_price) / SUM(SUM(quantity * unit_price)) OVER (), 1) AS share_pct
FROM orders
GROUP BY region
ORDER BY revenue DESC;

-- 2. Which product earns the most in each category?
-- Finding: Laptop, Desk and Pen Set lead their categories. Laptop alone is ₹40.7 lakh of ₹83.4 lakh.
WITH p AS (
    SELECT category, product, SUM(quantity * unit_price) AS revenue
    FROM orders
    GROUP BY category, product
)
SELECT category, product, revenue
FROM (SELECT *, RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rk FROM p)
WHERE rk = 1
ORDER BY revenue DESC;

-- 3. How does revenue change month to month?
-- Finding: Revenue swings sharply, from a 231.5% rise in February to a 64.7% fall in March. One month should not be read as a trend.
WITH m AS (
    SELECT strftime('%Y-%m', order_date) AS month, SUM(quantity * unit_price) AS revenue
    FROM orders
    GROUP BY month
)
SELECT month, revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month), 1) AS change_pct
FROM m
ORDER BY month;

-- 4. Which customers bring in most of the revenue?
-- Finding: The top five customers give 64.7% of revenue. Losing even one of them would be noticeable.
WITH c AS (
    SELECT customer, SUM(quantity * unit_price) AS revenue
    FROM orders
    GROUP BY customer
)
SELECT customer, revenue,
       ROUND(100.0 * SUM(revenue) OVER (ORDER BY revenue DESC, customer) / SUM(revenue) OVER (), 1) AS cumulative_pct
FROM c
ORDER BY revenue DESC, customer;

-- 5. What is the profit and margin by supplier?
-- Finding: Zenith brings the most profit but the lowest margin (20.6%). Orbit has the highest margin (43.3%) on very small sales.
SELECT p.supplier,
       SUM(o.quantity * o.unit_price) AS revenue,
       SUM(o.quantity * (o.unit_price - p.cost)) AS profit,
       ROUND(100.0 * SUM(o.quantity * (o.unit_price - p.cost)) / SUM(o.quantity * o.unit_price), 1) AS margin_pct
FROM orders o
JOIN products p ON o.product = p.product
GROUP BY p.supplier
ORDER BY profit DESC;

-- 6. Which regions reached their sales target?
-- Finding: North and East met their targets. South sold the most but still missed, because its target is the highest.
SELECT r.region, r.manager, r.target,
       SUM(o.quantity * o.unit_price) AS revenue,
       CASE WHEN SUM(o.quantity * o.unit_price) >= r.target THEN 'Met' ELSE 'Missed' END AS status
FROM regions r
LEFT JOIN orders o ON o.region = r.region
GROUP BY r.region, r.manager, r.target
ORDER BY revenue DESC;

-- 7. How are orders spread across value bands?
-- Finding: 48 orders of ₹50,000 and above make ₹65.9 lakh, about 79% of revenue. 66 small orders add under 1%.
SELECT CASE WHEN quantity * unit_price < 5000 THEN '1. Under 5,000'
            WHEN quantity * unit_price < 50000 THEN '2. 5,000 to 49,999'
            ELSE '3. 50,000 and above' END AS band,
       COUNT(*) AS orders,
       SUM(quantity * unit_price) AS revenue
FROM orders
GROUP BY band
ORDER BY band;
