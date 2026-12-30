import pandas as pd
from config.logger import logger

def explore_data(df):

    print("\n First five Records")
    print(df.head())

    print("\n Last five Records")
    print(df.tail())

    print("\n Database shape")
    print(df.shape)

    print("\n Datatype of records")
    print(df.dtypes)

    print("\n Database information")
    df.info()

    print("\n Statistical Data")
    print(df.describe())

    print("\n Total Columns")
    print(df.columns)

    print("\n Missing Values: ")
    print(df.isna().sum())

    print("\n Total no. of Duplicate Records: ")
    print(df.duplicated().sum())

    print("\n Unique batches: ")
    print(df["batch"].unique())

    print("\n Unique Trainees")
    print(df["trainee_id"].nunique())

    print("\n City wise count")
    print(df["city"].value_counts())

    logger.info("Data exploration completed")

    return df