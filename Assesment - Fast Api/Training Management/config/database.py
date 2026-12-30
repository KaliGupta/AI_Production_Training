import os
from dotenv import load_dotenv
from sqlalchemy import create_engine,URL

from sqlalchemy.orm import(
    sessionmaker,
    declarative_base
)

load_dotenv()


DB_USER=os.getenv("DB_USER","root")
DB_PASSWORD=os.getenv("DB_PASSWORD","root")
DB_PORT=int(os.getenv("DB_PORT","3306"))
DB_NAME=os.getenv("DB_NAME")
DB_HOST=os.getenv("DB_HOST")



DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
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

    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()

    return db
