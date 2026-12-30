from config.logging_config import logger
import pandas as pd

def explore_data(df,dataset_name):

    logger.info(f"Exploration started : {dataset_name}")

    print("\nFirst Five Records :\n")
    print(df.head())

    print("\nLast Five Records :\n")
    print(df.tail())

    print("\nShape of dataset :\n")
    print(df.shape)

    print("\nData Information :\n")
    df.info()

    print("\nColumn Names :\n")
    print(df.columns)

    print("\nData type of Columns\n")
    print(df.dtypes)

    print("\nstatistical summary\n")
    print(df.describe())

    print("\nIdentify missing values\n")
    print(df.isnull().sum())

    print("\nIdentify duplicate records\n")
    print(df[df.duplicated()])

    print("\nIdentify unique categories\n")
    print(df.nunique)

    print("\nCount category-wise records\n")
    print(df.value_counts())

    print("\nIdentify minimum value")
    print(df.min())

    print("\nIdentify maximum value")
    print(df.max())

    

    