import pandas as pd
import numpy as np
from config.logging_config import logger
from config.settings import REPORTS_DIR
 
def transform_sales(df,valid_products):
    logger.info("Sales transformation started")
    df=df.copy()
 
    df=df.merge(
        valid_products[["product_id","cost_price"]],
        on="product_id",
        how="left",
        validate="many_to_one"
    )
 
    #gross amount
    df["gross_amount"]=(
        df["quantity"]*df["unit_price"]
    )
 
    #discount amount
    df["discount_amount"] = (
        df["gross_amount"]*df["discount_percentage"]/100
    )
   
    #net amount
    df["net_amount"] = (
        df["gross_amount"]-df["discount_amount"]
    )
 
    df["total_cost"]=(df["quantity"]*df["cost_price"])
 
    #profit
    df["profit"] = (df["net_amount"] - df["total_cost"])
 
    #profit margin
    df["profit_margin"] = np.where(df["net_amount"] != 0,df["profit"] / df["net_amount"] * 100,0)
 
    #sales month
    df["sales_month"] = df["sales_date"].dt.month
 
    #sales year
    df["sales_year"] = df["sales_date"].dt.year
 
    #sales quarter
    df["sales_quarter"] = df["sales_date"].dt.quarter
 
    logger.info("Sales transformation completed")
    return df