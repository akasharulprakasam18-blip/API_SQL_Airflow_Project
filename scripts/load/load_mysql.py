import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


PROJECT_ROOT = Path(__file__).resolve().parents[2]
GOLD_FILE = PROJECT_ROOT / "data" / "processed" / "gold_products.csv"


def load_mysql():
    if not GOLD_FILE.exists():
        raise FileNotFoundError(f"Gold data file not found: {GOLD_FILE}")

    mysql_url = URL.create(
        "mysql+pymysql",
        username=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", "Akash18"),
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database=os.getenv("MYSQL_DATABASE", "ecommerce"),
    )
    engine = create_engine(mysql_url)

    df = pd.read_csv(GOLD_FILE)
    df.to_sql(
        "gold_products",
        con=engine,
        if_exists="replace",
        index=False,
    )
    print("Data Loaded Into MySQL")
    print("Rows Loaded:", len(df))
    return len(df)


if __name__ == "__main__":
    load_mysql()