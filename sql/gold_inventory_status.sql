CREATE OR REPLACE TABLE api_sql_airflow_project.default.gold_inventory_status AS
SELECT
    product_name,
    category,
    stock,
    CASE
        WHEN stock = 0 THEN 'OUT_OF_STOCK'
        WHEN stock < 10 THEN 'LOW_STOCK'
        ELSE 'IN_STOCK'
    END AS inventory_status
FROM api_sql_airflow_project.default.silver_products;