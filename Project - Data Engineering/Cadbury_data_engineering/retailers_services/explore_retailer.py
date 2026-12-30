from config.logging_config import logger


def explore_data(df):

    logger.info("Retailer data exploration started")

    print("First five records : ")
    print(df.head())

    print("Last five records : ")
    print(df.tail())

    print("Shape of dataset : ")
    print(df.shape)

    print("No. of columns in dataset : ")
    print(df.columns)

    print("Data infomation : ")
    df.info

    print("Data type of columns :")
    print(df.dtypes)

    print("Statistical summary :")
    print(df.describe())

    print("Identify missing value : ")
    print(df.isnull().sum())

    print("Identify duplicated records : ")
    print(df[df.duplicated()])

    print("Identify unique categories : ")
    print(df.nunique)

    print(len(df["contact_number"][0]))
