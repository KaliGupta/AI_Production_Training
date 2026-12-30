from config.database import Base
from sqlalchemy import (Column , String , DECIMAL , DATE)

class HSBC(Base):

    transaction_id = Column(
        String,
        primary_key=True,
       
    )
    customer_id = Column(
        String
    )
    customer_name = Column(
        String
    )
    account_number = Column(
        String
    )
    branch_name = Column(
        String
    )
    account_type = Column(
        String
    )
    transaction_type = Column(
        String
    )
    transaction_amount = Column(
        DECIMAL
    )
    transaction_date = Column(
        DATE
    )
    transaction_channel = Column(
        String
    )
    transaction_status = Column(
        String
    )
