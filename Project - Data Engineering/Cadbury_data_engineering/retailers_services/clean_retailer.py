from config.logging_config import logger
import pandas as pd

def clean_spaces(df):

    df = df.copy()

    for column in df.columns:

        df[column] = df[column].str.strip()

    df = df.replace(",",pd.NA)
    return df

def standarize_col_name(df):

    df = df.copy()

    for column in df.columns:

        df[column] = df[column].str.lower().str.replace(" ","_")

    return df

def clean_data(df):

    logger.info("Cleaning retailer dataset.")

    df = clean_spaces(df)

    df =  standarize_col_name(df)
    
    df["city"] = (df["city"].str.title())

    df["state"] = (df["state"].str.title())

    df["retailer_id"] = (df["retailer_id"].str.upper())

    # Identify and separate duplicate records
    duplicates = df[df.duplicated(keep=False)]

    df["registration_date"] = pd.to_datetime(df["registration_date"] , errors="coerce")


    return df   