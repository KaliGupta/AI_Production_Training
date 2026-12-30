from config.logging_config import logger
import pandas as pd

def clean_space(df):

    df = df.copy()

    for column in df.columns:

        df[column] = df[column].str.strip()

    df = df.replace(',',pd.NA)

    return df


def clean_product(df):

    logger.info("Cleaning of product dataset")

    df = clean_space(df)

    df["product_id"] = (
        df["product_id"].str.upper()
    )

    df["product_name"] = (
        df["product_name"].str.title()
    )

    df["category"] = (
            df["category"].str.title()
        )

    df["manufacturing_location"] = (
                df["manufacturing_location"].str.title()
            )

    df["status"] = (
                df["status"].str.title()
            )


    numeric_cols = ["cost_price", "weight_grams",  "selling_price"]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")


    return df

