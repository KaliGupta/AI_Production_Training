from sqlalchemy import (Numeric, Integer, Column, VARCHAR, ForeignKey)
from sqlalchemy.orm import relationship

from config.database import Base

from models.customer_model import Customer

class Orders(Base):

    __tablename__ = "Orders"

    order_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    order_reference = Column(
        VARCHAR(150),
        nullable=False
    )

    order_amount = Column(
        Numeric(12,2),
        nullable=False
    )

    payment_method = Column(
        VARCHAR(100),
        nullable=False
    )

    customer_id = Column(
        Integer,
        ForeignKey(Customer.customer_id)
    )

    status = Column(
        VARCHAR(20),
        default=True
    )

    customer = relationship(
        "Customer",
        back_populates="Orders"
    )