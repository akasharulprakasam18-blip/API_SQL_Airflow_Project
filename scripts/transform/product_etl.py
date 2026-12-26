from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "products.csv"
SILVER_FILE = PROJECT_ROOT / "data" / "processed" / "silver_products.csv"
GOLD_FILE = PROJECT_ROOT / "data" / "processed" / "gold_products.csv"


def transform_products(gold_only: bool = False):
    if not gold_only:
        if not RAW_FILE.exists():
            raise FileNotFoundError(f"Raw data file not found: {RAW_FILE}")

        df = pd.read_csv(RAW_FILE)
        if "id" in df.columns:
            df = df.drop_duplicates(subset=["id"], keep="last")

        numeric_columns = [
            "price",
            "splPrice",
            "exclusivePrice",
            "stock",
            "genderType",
        ]
        for column in numeric_columns:
            if column in df.columns:
                df[column] = pd.to_numeric(df[column], errors="coerce")

        if "product" in df.columns:
            df["product"] = df["product"].fillna("").astype(str).str.strip()

        SILVER_FILE.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(SILVER_FILE, index=False, encoding="utf-8")
        print(f"Silver CSV created: {SILVER_FILE}")
        print(f"Silver Records: {len(df)}")
        return str(SILVER_FILE)

    if not SILVER_FILE.exists():
        raise FileNotFoundError(f"Silver data file not found: {SILVER_FILE}")

    df = pd.read_csv(SILVER_FILE)
    if "category" not in df.columns:
        raise ValueError("Silver data must contain a 'category' column")

    gold = (
        df.groupby("category", dropna=False)
        .agg(
            product_count=("id", "count") if "id" in df.columns else ("category", "size"),
            average_price=("price", "mean") if "price" in df.columns else ("category", "size"),
            in_stock_count=("stock", lambda values: int((values > 0).sum()))
            if "stock" in df.columns
            else ("category", "size"),
        )
        .reset_index()
    )
    GOLD_FILE.parent.mkdir(parents=True, exist_ok=True)
    gold.to_csv(GOLD_FILE, index=False, encoding="utf-8")
    print(f"Gold CSV created: {GOLD_FILE}")
    print(f"Gold Records: {len(gold)}")
    return str(GOLD_FILE)


if __name__ == "__main__":
    transform_products()
    transform_products(gold_only=True)