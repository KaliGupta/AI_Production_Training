from sqlalchemy import (Integer, Column, VARCHAR)

from sqlalchemy.orm import relationship

from config.database import Base

from models.order_model import Orders 

class Customer(Base):

    __tablename__ = "Customer"

    customer_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    customer_name = Column(
        VARCHAR(100),
        primary_key=True
    )

    description = Column(
        VARCHAR(255)
    )

    status = Column(
        VARCHAR(20),
        default=True
    )

    Orders = relationship(
        "Orders",
        back_populates="Customer",
        cascade="all , delete-orphan"
    )