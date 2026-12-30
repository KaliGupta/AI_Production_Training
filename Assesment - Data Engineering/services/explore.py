import pandas as pd 

def explore_data(df):

    print("First five records : \n")
    print(df.head())

    print("Last five records : \n")
    print(df.tail())

    print("Shape of dataset : \n")
    print(df.shape)

    print("Data information : \n")
    df.info()

    print("No. of columns : \n")
    print(df.columns)

    print("Data type of column : \n")
    print(df.dtypes)

    print("Missing records : \n")
    print(df.isnull().sum())

    print("Duplicate records : \n")
    print(df[df.duplicated()])

    print("Unique values : \n")
    print(df.nunique)

    df["account_number"] = pd.to_numeric(df["account_number"])

    print("Stastical information : \n")
    print(df.describe())