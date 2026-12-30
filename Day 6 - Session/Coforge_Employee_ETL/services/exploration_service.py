from config.logging_config import logger
import pandas as pd 

def explore_data(df, dataset_name):

    logger.info(
        f"Exploring dataset: {dataset_name}"
    )

    print("\nFirst Five Records : ")
    print(df.head())

    print("\nLast Five Records : ")
    print(df.tail())

    print("\nShape of dataset: ")
    print(df.shape)

    print("\nDataset Information: ")
    df.info

    print("\nNo. of Columns: ")
    print(df.columns)

    print("\nStatistical data: ")
    print(df.describe(include="all"))

    print("\nData type: ")
    print(df.dtypes)

    print("\nMissing Values: ")
    print(df.isnull().sum())

    print("\nDuplicate Records")
    print(df[df.duplicated()])


    for column in df.columns:

        print(f"\nUnique Values: {column}")
        print(df[column].unique())

        print("\nUnique Value count")
        print(df.nunique())

    logger.info(f"Exploration Completed")