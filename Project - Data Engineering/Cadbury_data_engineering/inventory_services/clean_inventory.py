from config.logging_config import logger
import pandas as pd

def clean_space(df):

    df = df.copy()

    for columns in df.columns:

        df[columns] = df[columns].str.strip().str.lower().str.title().str.replace(' ','_')

    df = df.replace(",",pd.NA)

    return df


def clean_data(df):

    logger.info("Cleaning of inventory data ....")

    df = clean_space(df)

    df["last_updated"] = pd.to_datetime(df["last_updated"],errors="coerce")

    numeric_colums = [
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "reorder_level"
    ]

    for column in numeric_colums:

        df[column] = pd.to_numeric(df[column] , errors="coerce")


    return df

    

    
    

    