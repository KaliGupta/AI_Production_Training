import pandas as pd
from services.extract_service import extract_data
from services.explore_service import explore_data
from services.clean_service import clean_data

df = extract_data("data/house_maintenance_raw.csv")

df = explore_data(df)

df = clean_data(df)
print(df.columns)
print(df["status"])
