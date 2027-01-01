
import pandas as pd
import json
from pathlib import Path


def load_all(raw_dir):
    """Load all five Brightside Outdoor source datasets."""

    raw_dir = Path(raw_dir)

    customers = pd.read_csv(
        raw_dir / "customers.csv",
        parse_dates=["signup_date"]
    )

    orders = pd.read_csv(
        raw_dir / "orders.csv",
        parse_dates=["order_date"]
    )

    order_lines = pd.read_csv(
        raw_dir / "order_lines.csv"
    )

    returns = pd.read_excel(
        raw_dir / "returns.xlsx",
        sheet_name="Returns",
        skiprows=3
    )

    with open(raw_dir / "products.json", "r") as f:
        products_data = json.load(f)

    products = pd.DataFrame(products_data["products"])

    return customers, orders, order_lines, products, returns
