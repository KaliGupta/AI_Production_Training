import pandas as pd
import numpy as np

 
def add_rejection_reason(df, condition,reason):
 
    condition=condition.fillna(False)
 
    df.loc[condition,"rejection_reason"] +=(
        reason + ";"
    )
 

def reject_duplicates(df, columns, reason):
 
    valid_rows=df[
        df["rejection_reason"]==""
    ]
 
    duplicate_indexes=valid_rows[
        valid_rows.duplicated(
            subset=columns,
            keep="first"
        )
    ].index
 
    df.loc[
        duplicate_indexes,
        "rejection_reason"
    ] += reason +";"
 
 
def validate_data(df):
 
 
    df=df.copy()
 
    df["rejection_reason"] = ""
 
    #validate department id
 
    #valiadte department value
    add_rejection_reason(
        df,
        df["customer_name"].isna(),
        "Missing customer name"
    )
 
    #validate location
    add_rejection_reason(
        df,
        df["customer_id"].isna(),
        "Missing customer id"
    )
    return df