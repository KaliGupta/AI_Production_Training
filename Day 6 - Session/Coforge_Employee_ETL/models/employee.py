from sqlalchemy import ( String , Date, Float , ForeignKey, Column)
from config.database import base

class Employee(base):

    __tablename__ = "employees"

    employee_id = Column(
        String(10),
        primary_key=True
    )

    employee_name = Column(
        String(100),
        nullable=False
    )

    department_id = Column(
        String(10),
        ForeignKey("departments.department_id"),
        nullable=False
    )

    gender = Column(
        String(20),
        nullable=False
    )

    joining_date = Column(
        Date,
        nullable=False
    )

    experience = Column(
        Float,
        nullable=False
    )