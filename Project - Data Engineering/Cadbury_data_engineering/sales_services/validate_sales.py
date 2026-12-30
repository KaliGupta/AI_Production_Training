import pandas as pd
from config.logging_config import logger
from config.settings import REPORTS_DIR
 
def validate_sales(df,valid_products,valid_retailers):
    logger.info("Sales validation started")
    df=df.copy()
 
    df["rejection_reason"]=""
 
    def reject(condition,reason):
        df.loc[condition,"rejection_reason"]+=reason+";"
 
    duplicate_sales=(df["sales_id"].isna()|df["sales_id"].duplicated(keep=False))
    reject(duplicate_sales,"S01: Missing or duplicate sales ID")
 
    invalid_product=~df["product_id"].isin(valid_products["product_id"])
    reject(invalid_product,"S02: Product id does not exist")
 
    invalid_retailer=~df["retailer_id"].isin(valid_retailers["retailer_id"])
    reject(invalid_retailer,"S03: Retailer ID does not exist")
 
    invalid_quantity=(df["quantity"].isna() |
    (df["quantity"]<=0) |
    (df["quantity"] % 1 != 0)
    )
    reject(invalid_quantity,"S04: invalid quantity")
 
    invalid_price=(df["unit_price"].isna()|(df["unit_price"]<=0)
    )
    reject(invalid_price,"S05: Invalid unit price")
 
    invalid_discount=(
        df["discount_percentage"].isna()|
        (df["discount_percentage"]<0)|
        (df["discount_percentage"]>100)
    )
    reject(invalid_discount,"S06: Invalid discount percentage")
 
    invalid_date=df["sales_date"].isna()
    reject(invalid_date,"S07: invalid sales date")
 
    future_date=df["sales_date"]>pd.Timestamp.today().normalize()
    reject(future_date,"S08: Future sales date")
 
    invalid_payment= ~df["payment_mode"].isin(
        ["Cash","Card","UPI","Credit"]
    )
    reject(invalid_payment,"S09: Invalid payment mode")
 
    invalid_status= ~df["payment_status"].isin(
        ["Paid","Pending"]
    )
    reject(invalid_status,"S10: invalid payment status")
 
    rejected_sales=df[df["rejection_reason"] != ""].copy()
 
    valid_sales=df[df["rejection_reason"]==""].copy()
 
    valid_sales.drop(columns=["rejection_reason"],inplace=True)
 
    logger.info("Sales validation completed")
    return valid_sales,rejected_sales
 