import numpy as np
import pandas as pd

def transform_data(df):

    df["transaction_month"] = (
        df["transaction_date"].dt.month
    )

    conditions = [
        df["transaction_amount"] < 5000,
        df["transaction_amount"] > 10000,
    ]

    categories = [
        "Low",
        "High"
    ]

    df["transaction_category"] = np.select(
        conditions,
        categories,
        default="Medium"
    )

    return df

