import pandas as pd
from config.logging_config import logger
from config.settings import DATA_DIR


def extract_data():

    logger.info("Extraction of retailer data started")

    retailer_df = pd.read_csv(DATA_DIR / "retailers.csv" , dtype="string")

    logger.info("Extraction completed")

    return retailer_df

    