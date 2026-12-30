from config.logging_config import logger
import pandas as pd
from config.settings import DATA_DIR

def extract_inventory_data():

    logger.info("Data Extraction started .....")

    inventory_df = pd.read_csv(DATA_DIR / "inventory.csv" , dtype="string")

    logger.info("Data Extraction completed ......")

    return inventory_df