from config.logging_config import logger
import pandas as pd
from config.settings import REPORTS_DIR
 
def explore_sales(df):
 
    logger.info("Exploration of sales started ....")
 
 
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
 
    print('\n Identify maximum value')
    print(df.max())
 
    logger.info("Sales exploration completed")
    return df