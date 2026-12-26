CREATE OR REPLACE TABLE api_sql_airflow_project.default.gold_revenue_analytics AS

SELECT
    category,
    COUNT(*) AS total_products,
    SUM(price * stock) AS inventory_value,
    AVG(price) AS average_price
FROM api_sql_airflow_project.default.silver_products
GROUP BY category;