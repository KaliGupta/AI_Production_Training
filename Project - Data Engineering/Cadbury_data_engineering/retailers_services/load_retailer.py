from config.settings import (
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR
)
from config.logging_config import logger
from config.database import base, engine

def save_clean_data(Retailer):

    Retailer.to_csv(
        CLEANED_DIR / "retailer_cleaned_data.csv",
        index=False
    )

    logger.info("Retailer cleaned data file genrated")

def save_rejected_data(Retailer):

    Retailer.to_csv(
        REJECTED_DIR / "retailer_rejected_data.csv",
        index = False
    )

    logger.info("Retailer rejected data file genrated")

def load_data(Retailer):

    logger.info("Data loading ....")
    base.metadata.create_all(bind = engine)

    retailer_column = [
        "retailer_id",
        "retailer_name",
        "retailer_type",
        "city",
        "state",
        "region",
        "contact_number",
        "registration_date",
        "status"
    ]

    retailer_data = Retailer[
        retailer_column
    ].copy()

    with engine.begin() as connection:

        retailer_data.to_sql(
            name="retailer",
            con = connection,
            if_exists = "append",
            index = False
        )

        logger.info("Load Successfully ......")