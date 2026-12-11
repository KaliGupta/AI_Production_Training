from sqlalchemy import Column, Integer, String, Numeric,create_engine

from sqlalchemy.orm import relationship

from config.database import Base

from models.department_model import Department

class Employee(Base):

    __tablename__ = "employee"

    employee_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    employee_name = Column(
        String(100),
        nullable=False
    )


    salary = Column(
        Numeric(12,2),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    city = Column(
        String(100),
        nullable=False
    )

    # one employee can have multiple department
    departments = relationship(
        "Department",
        back_populates="employee",
        cascade="all, delete-orphan"
    )