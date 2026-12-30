from config.database import Base
from sqlalchemy import Integer,Column , String


class Trainer(Base):

    __tablename__ = "Trainer"

    trainer_id = Column(
        Integer,
        primary_key=True
    )

    trainer_name = Column(
        String(20),
        nullable=False
    )

    trainer_email = Column(
        String(50),
        nullable=False
    )

    trainer_technology = Column(
        String(100),
        nullable=False
    )

    trainer_experience = Column(
        String(20)
    )

    trainer_city = Column(
        String(30)
    )

    trainer_Hourlylate = Column(
        Integer
    )

