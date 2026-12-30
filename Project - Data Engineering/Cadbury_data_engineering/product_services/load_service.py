from config.database import base , engine
from config.logging_config import logger
from config.settings import(
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR
)

def save_clean_data(Product):

    Product.to_csv(
        CLEANED_DIR / "product_data.csv",
        index = False
    )

    logger.info("Cleaned csv file genrated")

def save_rejected_data(Product):

    Product.to_csv(
        REJECTED_DIR / "rejected_product.csv",
        index = False
    )

    logger.info("Rejected csv file genrated")

    
def load_into_database(Product):
    logger.info("Product data loading ...")
    base.metadata.create_all(bind=engine)
    product_columns=[
            "product_id" ,
            "product_name" ,
            "category" ,
            "weight_grams" ,
            "cost_price" ,
            "selling_price" ,
            "manufacturing_location",
            "status"
        ]

    product_data = Product[
        product_columns
    ].copy()

    with engine.begin() as connection:

        product_data.to_sql(
            name ="products",
            con = connection,
            if_exists = "append",
            index = False
        )

        logger.info("Data loading completed")