from datetime import datetime, timedelta
import sys
from pathlib import Path

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.extract.extract_products import extract_products
from scripts.load.load_databricks import load_databricks
from scripts.load.load_mysql import load_mysql


default_args = {
    "owner": "data_engineering",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="api_sql_airflow_project",
    description="Retail Product Analytics ETL Pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["api", "databricks", "etl"],
) as dag:

    extract = PythonOperator(
        task_id="extract_products",
        python_callable=extract_products,
    )

    load = PythonOperator(
        task_id="load_mysql",
        python_callable=load_mysql,
    )

    upload_to_databricks = PythonOperator(
        task_id="upload_products_to_databricks",
        python_callable=load_databricks,
    )

    run_databricks = DatabricksRunNowOperator(
        task_id="run_databricks_etl",
        databricks_conn_id="databricks_default",
        job_id=512981764659357,
        wait_for_termination=True,
    )

    extract >> [load, upload_to_databricks]
    upload_to_databricks >> run_databricks