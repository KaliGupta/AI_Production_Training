from sqlalchemy import Integer, String, Column
from config.database import Base

class Feedback(Base):

    __tablename__ = "Feedback"

    feedback_id = Column(
        Integer,
        primary_key=True
    )

    employee_name = Column(
        String(20)
    )

    department = Column(
        String(20)
    )

    feedback_category = Column(
        String(50)
    )

    rating = Column(
        Integer
    )

    comments = Column(
        String(100)
    )


