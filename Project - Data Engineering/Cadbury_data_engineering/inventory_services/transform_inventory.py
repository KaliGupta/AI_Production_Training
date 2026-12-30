from config.logging_config import logger
import numpy as np
import pandas as pd
from config.settings import CLEANED_DIR

def transform_inventory_data(df):

    logger.info("Transformation of inventory data started ....")

    df = df.copy()

    product = pd.read_csv(CLEANED_DIR / "product_data.csv")

    df["available_stock"] = df["opening_stock"] + df["received_stock"]

    df["closing_stock"] = df["available_stock"] - df["dispatched_stock"] - df["damaged_stock"]

    df["inventory_value"] = df["closing_stock"] * product["cost_price"]

    df["closing_stock"] = pd.to_numeric(df["closing_stock"], errors="coerce")
    df["reorder_level"] = pd.to_numeric(df["reorder_level"], errors="coerce")

    conditions = [
    (df["closing_stock"] == 0).fillna(False),
    ((df["closing_stock"] > 0) & (df["closing_stock"] <= df["reorder_level"])).fillna(False),
    (df["closing_stock"] > df["reorder_level"]).fillna(False)
    ]

    categories = [
    "Out of Stock",
    "Low Stock",
    "Available"
    ]


    df["stock_status"] = np.select(
       condlist=conditions,
       choicelist=categories,
       default="Unknown"
   )

    return df