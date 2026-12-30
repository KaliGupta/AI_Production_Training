from config.settings import (
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR
)
from config.logging_config import logger
from config.database import base, engine

def save_clean_data(Inventory):

    Inventory.to_csv(
        CLEANED_DIR / "inventory_cleaned_data.csv",
        index=False
    )

    logger.info("Inventory cleaned data file genrated")

def save_rejected_data(Inventory):

    Inventory.to_csv(
        REJECTED_DIR / "inventory_rejected_data.csv",
        index = False
    )

    logger.info("Inventory rejected data file genrated")

def load_data(Inventory):

    logger.info("Data loading ....")
    base.metadata.create_all(bind = engine)

    Inventory_column = [
        "inventory_id",
        "product_id",
        "warehouse_name",
        "warehouse_city",
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "reorder_level",
        "last_updated"
    ]

    Inventory_data = Inventory[
        Inventory_column
    ].copy()

    with engine.begin() as connection:

        Inventory_data.to_sql(
            name="Inventory",
            con = connection,
            if_exists = "append",
            index = False
        )

        logger.info("Load Successfully ......")