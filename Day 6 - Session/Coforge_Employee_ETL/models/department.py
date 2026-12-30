from sqlalchemy import Column , String , Float
from config.database import base

class Department(base):

    __tablename__ = "departments"

    department_id = Column(
        String(10),
        primary_key=True
    )

    department_name = Column(
        String(100),
        nullable=False
    )

    location = Column(
        String(100),
        nullable=False
    )

    department_budget = Column(
        Float,
        nullable=False
    )