import pandas as pd
import numpy as np

from config.logging_config import logger

def transform_product(df):

    logger.info("Transforming product dataset")

    df = df.copy()

    df["product"] = (df["selling_price"] - df["cost_price"])

    return df
