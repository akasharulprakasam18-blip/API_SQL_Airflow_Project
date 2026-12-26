CREATE OR REPLACE TABLE api_sql_airflow_project.default.silver_products AS
SELECT
    id,
    TRIM(product) AS product_name,
    UPPER(category) AS category,
    artist,
    price,
    stock,
    genderType
FROM api_sql_airflow_project.default.raw_products
WHERE price > 0
  AND stock >= 0;