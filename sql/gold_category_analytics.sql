CREATE OR REPLACE TABLE api_sql_airflow_project.default.gold_category_summary AS
SELECT
    category,
    COUNT(*) AS total_products,
    AVG(price) AS avg_price,
    SUM(stock) AS total_stock,
    MAX(price) AS max_price
FROM api_sql_airflow_project.default.silver_products
GROUP BY category;