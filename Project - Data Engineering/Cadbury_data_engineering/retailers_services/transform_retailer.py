from config.logging_config import logger

def transform_data(df):

    logger.info("Transform data .....")

    df = df.copy()

    return df