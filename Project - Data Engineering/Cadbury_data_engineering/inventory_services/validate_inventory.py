import pandas as pd
import numpy as np
from config.logging_config import logger
from config.settings import CLEANED_DIR

def add_rejection_reason(df , condition , reason):

    condition = condition.fillna(False)

    df.loc[condition, "rejected_reason"] += (
        reason + ';'
    )


def seprate_records(df):

    valid_records = df[
        df["rejected_reason"] == ""
    ].copy()

    rejected_records = df[
        df["rejected_reason"] != ""
    ].copy()

    valid_records = valid_records.drop(
        columns = ["rejected_reason"]
    )

    return valid_records , rejected_records

def rejected_duplicates(df , column , reason):

    valid_rows = df[
        df["rejected_reason"] == ""
    ]

    duplicated_indexes = valid_rows[
            valid_rows.duplicated(
                subset=column,
                keep="first"
            )
        ].index
    
    df.loc[
            duplicated_indexes,
            "rejected_reason"
        ] += reason + ';'


def valid_inventory(df):

    logger.info("Validate inventory dataset")

    df = df.copy()

    df["rejected_reason"] = ""

    valid_id = df["inventory_id"].str.fullmatch(
            r"I\d{3}",
            na=False
        )
    
    add_rejection_reason(
            df,
            ~valid_id,
            "Invalid Inventory ID"
        )

    Invalid_id = (df["inventory_id"].duplicated())

    add_rejection_reason(
        df,
        Invalid_id,
        "Invalid inventory id"
    )

    valid_opening_stock = (
        df["opening_stock"] >= 0)

    add_rejection_reason(
        df,
        ~valid_opening_stock,
        "Invalid opening stock"
    )

    valid_received_stock = (
        df["received_stock"] >= 0
    )

    add_rejection_reason(
        df,
        ~valid_received_stock,
        "Invalid received stock"
    )

    valid_dispatched_stock = (
        df["dispatched_stock"]  <=   df["opening_stock"] + df["received_stock"]
    )

    add_rejection_reason(
        df,
        ~valid_dispatched_stock,
        "Invalid dispatched stock"
    )

    valid_damaged_stock = (
        df["damaged_stock"] <=  df["opening_stock"] + df["received_stock"]
    )

    add_rejection_reason(
        df,
        ~valid_damaged_stock,
        "Invalid damaged stock"
    )

    valid_reorder_level = (
        df["reorder_level"] >=0
    )

    add_rejection_reason(
        df,
        ~valid_reorder_level,
        "Invalid reorder level"
    )

    valid_warehouse_name = (
        df["warehouse_name"].notna()
    )

    add_rejection_reason(
        df,
        ~valid_warehouse_name,
        "Invalid warehouse name"
    )

    valid_last_updated = (
        df["last_updated"].notna()
       
    )

    add_rejection_reason(
        df,
        ~valid_last_updated,
        "Invalid last updated date"
    )

    product = pd.read_csv(CLEANED_DIR / "product_data.csv")

    valid_product_id = (
        df["product_id"].isin(product["product_id"])
    )

    add_rejection_reason(
        df,
        ~valid_product_id,
        "Invalid product id"
    )

    return seprate_records(df)