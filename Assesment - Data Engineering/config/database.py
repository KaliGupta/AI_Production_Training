from config.settings import (
    DB_HOST,
    DB_NAME,
    DB_PASSWORD,
    DB_PORT,
    DB_USER
)
from sqlalchemy.engine import create_engine  , URL
from sqlalchemy.orm import (sessionmaker , declarative_base)

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    port=DB_PORT,
    password=DB_PASSWORD,
    database=DB_NAME
)

engine = create_engine(
    DATABASE_URL
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()