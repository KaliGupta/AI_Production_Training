from sqlalchemy import (Column , Integer , String, DECIMAL)
from config.database import base


class Product(base):

    __tablename__ = "Product"

    product_id = Column(
        String,
        primary_key=True
    )

    product_name = Column(
        String
    )

    category = Column(
        String
    )

    weight_grams = Column(
        Integer
    )

    cost_price = Column(
        DECIMAL
    )

    selling_price = Column(
        DECIMAL
    )

    manufacturing_location = Column(
        String
    )

    status = Column(
        String
    )

    

