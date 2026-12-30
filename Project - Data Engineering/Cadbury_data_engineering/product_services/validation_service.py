import pandas as pd
import numpy as np
from config.logging_config import logger

def add_rejection_reason(df , condition , reason):

    condition = condition.fillna(False)

    df.loc[condition,"rejected_reason"] +=(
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

def rejected_duplicates(df, column , reason):

    valid_rows = df[
        df["rejected_reason"] == ""
    ]

    duplicate_indexes = valid_rows[
        valid_rows.duplicated(
            subset=column,
            keep="first"
        )
    ].index

    df.loc[
        duplicate_indexes,
        "rejected_reason"
    ] += reason + ';'

def validate_product(df):

    logger.info("Validating Products")

    df = df.copy()

    df["rejected_reason"] = ""

    valid_id = df["product_id"].str.fullmatch(
        r"P\d{3}",
        na=False
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "Invalid product id"
    )

    Invalid_id = (
        df["product_id"].duplicated()
    )

    add_rejection_reason(
            df,
            Invalid_id,
           "Invalid product id"
        )

    add_rejection_reason(
        df,
        df["product_name"].isna(),
        "Missing product name"
    )

    valid_weight_grams = (
        df["weight_grams"].gt(0))

    add_rejection_reason(
        df,
        ~valid_weight_grams,
        "Invalid weight grams"
    )

    valid_cost_price = (df["cost_price"].gt(0))

    add_rejection_reason(
        df,
        ~valid_cost_price,
        "Invalid cost price"
    )

    valid_selling_price = (
        df["selling_price"] >= df["cost_price"]
    )

    add_rejection_reason(
        df,
        ~valid_selling_price,
        "Invalid selling price"
    )

    status = (
        df["status"].isin(["Inactive" , "Active"])
    )

    add_rejection_reason(
        df,
        ~status,
        "Invalid status "
    )

    return seprate_records(df)

