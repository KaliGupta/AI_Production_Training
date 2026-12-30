import os
from dotenv import load_dotenv

# load env variable
load_dotenv()

# database config
DB_NAME=os.getenv("DB_NAME"),
DB_HOST=os.getenv("DB_HOST","localhost"),
DB_PASSWORD=os.getenv("DB_PASSWORD"),
DB_PORT=int(os.getenv("DB_PORT","3306"))
DB_USER=os.getenv("DB_USER","root")

# application config
APP_NAME = os.getenv("APP_NAME","Customer & Order Management API")

LOG_LEVEL = os.getenv("LOG_LEVEL","INFO")



