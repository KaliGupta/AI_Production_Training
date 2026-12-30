import pandas as pd
from config.logging_config import logger
from config.settings import DATA_DIR

def extract_data():

    logger.info("Data extraction started ....")

    sales_df = pd.read_csv(DATA_DIR / "sales.csv" , dtype="string")

    logger.info("Data extraction completed ....")

    return sales_df