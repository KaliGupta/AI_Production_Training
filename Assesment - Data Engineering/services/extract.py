import pandas as pd


def extract_data():

    hsbc_df = pd.read_csv("data/hsbc_raw_transactions.csv")

    return hsbc_df