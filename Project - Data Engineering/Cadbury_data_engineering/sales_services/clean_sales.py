import pandas as pd
import numpy as np
from config.logging_config import logger
from config.settings import REPORTS_DIR
 
def clean_sales(df):
    logger.info("Sales cleaning started")
    df=df.copy()
 
    df.columns=(
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ","_")
    )
 
    for col in df.select_dtypes(include=["object","string"]).columns:
        df[col]=df[col].astype("string").str.strip()
 
    df.replace(
        ["","NA","N/A","na","n/a","NULL","null","None","missing"],
        np.nan,
        inplace=True
    )
 
    df["sales_id"]=df["sales_id"].str.upper()
    df["product_id"]=df["product_id"].str.upper()
    df["retailer_id"]=df["retailer_id"].str.upper()
 
    numeric_columns=[
        "quantity",
        "unit_price",
        "discount_percentage"
    ]
 
    for col in numeric_columns:
        df[col]=pd.to_numeric(df[col],errors="coerce")
 
    df["sales_date"]=pd.to_datetime(df["sales_date"],errors="coerce")
 
    df["payment_mode"]=(df["payment_mode"].str.upper().replace({
        "CASH":"Cash",
        "CARD":"Card",
        "UPI":"UPI",
        "CREDIT":"Credit"
    })
    )
 
    df["payment_status"]=df["payment_status"].str.title()
 
    logger.info("Sales cleaning completed")
    return df
 