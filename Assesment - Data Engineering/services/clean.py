import pandas as pd
import numpy as np


def clean_data(df):

    df = df.copy()

    df["customer_name"] = df["customer_name"].str.strip().str.title()

    df["branch_name"] = df["branch_name"].str.title()

    df["account_type"] = df["account_type"].str.title()

    df["transaction_type"] = df["transaction_type"].str.title()

    df["transaction_channel"] = df["transaction_channel"].str.title()

    df["transaction_status"] = df["transaction_status"].str.title()

    duplicated_records = df["transaction_id"].duplicated()

    df["transaction_id"] = ~duplicated_records

    df["transaction_amount"] = pd.to_numeric(df["transaction_amount"] , errors="coerce")

    df["transaction_date"] = pd.to_datetime(df["transaction_date"] , errors="coerce")

    df.replace(
        ["N/A", "NA" , "na" , "null" ].np., inplace = True
    )

    return df







