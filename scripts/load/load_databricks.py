from pathlib import Path

from airflow.hooks.base import BaseHook
from databricks.sdk import WorkspaceClient


PROJECT_ROOT = Path(__file__).resolve().parents[2]

PRODUCTS_FILE = (
    PROJECT_ROOT / "data" / "raw" / "products.csv"
)

DATABRICKS_CONN_ID = "databricks_default"

VOLUME_PATH = (
    "/Volumes/api_sql_airflow_project/"
    "default/product_files/products.csv"
)


def load_databricks():

    # Check CSV file
    if not PRODUCTS_FILE.is_file():
        raise FileNotFoundError(
            f"CSV not found: {PRODUCTS_FILE}"
        )

    # Read Airflow connection
    connection = BaseHook.get_connection(
        DATABRICKS_CONN_ID
    )

    if not connection.password:
        raise ValueError(
            "Databricks token is missing"
        )

    # Connect to Databricks
    client = WorkspaceClient(
        host=connection.host,
        token=connection.password,
    )

    # Upload CSV
    with PRODUCTS_FILE.open("rb") as file:
        client.files.upload(
            file_path=VOLUME_PATH,
            contents=file,
            overwrite=True,
        )

    print("CSV uploaded successfully!")
    print(f"Destination: {VOLUME_PATH}")


if __name__ == "__main__":
    load_databricks()
