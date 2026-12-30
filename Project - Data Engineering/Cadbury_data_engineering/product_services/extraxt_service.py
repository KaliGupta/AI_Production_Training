import pandas as pd
from config.settings import DATA_DIR
from config.logging_config import logger

def extract_data():

   logger.info("Data Extraction Started")

   product_df = pd.read_csv(DATA_DIR / "products.csv" , dtype="string")

   logger.info("Product data extraction")

   return product_df

