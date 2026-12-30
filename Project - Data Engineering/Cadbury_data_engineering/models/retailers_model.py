from sqlalchemy import (Integer , Column , String , Date)
from config.database import base

class Retailers(base):

    __tablename__ = "Retailers"

    retailer_id = Column(
        String,
        primary_key=True
    )
    retailer_name = Column(
        String
    )
    retailer_type = Column(
        String
    )
    city = Column(
        String
    )
    state = Column(
        String
    )
    region = Column(
        String
    )
    contact_number = Column(
        Integer
    )
    registration_date = Column(
        Date
    )
    status = Column(
        String
    )

