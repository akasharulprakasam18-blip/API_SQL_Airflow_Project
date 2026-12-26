CREATE OR REPLACE TABLE api_sql_airflow_project.default.gold_product_performance AS

SELECT
    product_name,
    category,
    price,
    stock,
    (price * stock) AS inventory_value
FROM api_sql_airflow_project.default.silver_products;
