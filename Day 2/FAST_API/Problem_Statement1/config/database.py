import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , DeclarativeBase
from sqlalchemy.engine import URL

load_dotenv()

class Base(DeclarativeBase):
    pass
database_url = URL.create(
    drivername ="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_Password"),
    host=os.getenv("DB_Host"),
    port=int(os.getenv("DB_Port","3306")),
    database=os.getenv("DB_Name","EmployeeLeavePolicySystem")
)

engine = create_engine(
    database_url
)

sessionlocal = sessionmaker(
    bind = engine,
    autoflush=False
)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()