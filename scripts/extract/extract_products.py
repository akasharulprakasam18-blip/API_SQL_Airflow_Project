from pathlib import Path

import pandas as pd
import requests


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_FILE = PROJECT_ROOT / "data" / "raw" / "products.csv"
URL = "https://api.thesouledstore.com/api/v2/pre-order/products/listing"


def extract_products():
    headers = {
        "accept": "application/json, text/plain, */*",
        "content-type": "application/json",
    }
    payload = {
        "category": "jackets",
        "tags": "",
        "artist": "",
        "filters": {"sort": "Relevance"},
        "page": 1,
        "offset": 24,
        "tiptile": 1,
        "is_exclusive": 0,
        "gender_type": 1,
    }

    response = requests.post(URL, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    data = response.json()
    products = data.get("products")
    if not isinstance(products, list):
        raise ValueError("API response does not contain a 'products' list")

    df = pd.DataFrame(products)
    if df.empty:
        raise ValueError("API returned no products")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    print(f"CSV created: {OUTPUT_FILE}")
    print(f"Total Records: {len(df)}")
    return str(OUTPUT_FILE)


if __name__ == "__main__":
    extract_products()