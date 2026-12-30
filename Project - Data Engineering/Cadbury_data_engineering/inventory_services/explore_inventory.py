from config.logging_config import logger
import pandas as pd
from config.settings import REPORTS_DIR

# def save_exploration_data(inventory):

#     inventory.to_csv(
#         REPORTS_DIR / "inventory_data_exploration.csv",
#         index = False
#     )

#     logger.info("Exploration file loaded ....")

def explore_data(df):

    logger.info("Exploration of data started ....")


    print("First Five records")
    print(df.head())

    print("\n Last Five records")
    print(df.tail())

    print("\n Column Names")
    print(df.columns)

    print("\n Data types")
    print(df.dtypes)

    print('\n Dataset information')
    df.info()

    print('\n Statistical summary of dataset')
    print(df.describe())

    print('\n Identify missing value')
    print(df.isnull().sum())

    print('\n Identify duplicate records')
    print(df.duplicated())

    print('\n Identify unique category')
    print(df.nunique())

    print('\n count category-wise records')
    print(df.value_counts())

    print('\n Identify minimum value')
    print(df.min())

    print('\n Idemtify maximum value')
    print(df.max())

    

   
