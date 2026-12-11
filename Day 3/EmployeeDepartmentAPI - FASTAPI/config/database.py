from sqlalchemy import create_engine 
from sqlalchemy.engine import URL

from sqlalchemy.orm import(
    sessionmaker,
    declarative_base
)

from config.settings import(
    DB_USER,
    DB_HOST,
    DB_PASSWORD,
    DB_PORT,
    DB_NAME
)

# Create database connection URL
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

#Create database engine
engine = create_engine(
    DATABASE_URL
)

#Create database session
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Base class from models
Base = declarative_base()

#Provide database session
def get_db():

    db=SessionLocal()

    try:
        yield db

    finally:
        db.close()