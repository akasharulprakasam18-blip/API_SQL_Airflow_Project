# API SQL Airflow Project

## Project Overview
This project extracts e-commerce product data
using Python and stores it in CSV format.

The data is processed in Databricks using
Raw, Silver, and Gold layers.

Apache Airflow triggers the Databricks ETL Job
to execute SQL transformations.

## Technologies
- Python
- SQL
- Databricks
- Apache Airflow
- REST API

## Architecture
API → Python → CSV → Databricks Raw

Databricks Raw → Silver → Gold

Airflow → Databricks Job

## Analytics
- Category analytics
- Inventory monitoring
- Revenue analytics
- Product performance

## Future Improvements
- Automatic Raw data loading
- Data quality checks
- Monitoring