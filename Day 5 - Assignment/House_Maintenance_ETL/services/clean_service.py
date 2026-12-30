import pandas as pd 
from config.logger import logger

def clean_data(df):

    df = df.copy()

    df = df.dropna(how = "all")

    df["request_id"] = df["request_id"].str.strip().str.upper()

    df["resident_name"] = df["resident_name"].str.strip().str.title()

    df["resident_name"] = df["resident_name"].fillna("Unknown")

    df["email"]= df["email"].str.strip().str.lower()

    df["tower"]=df["tower"].str.strip().str.upper().str.split().str[-1]


    df["maintenance_category"]=df["maintenance_category"].str.lower().str.title()

    df["maintenance_category"]=df["maintenance_category"].str.replace('Electricity','Electrical')

    df["request_datetime"]=df["request_datetime"].str.replace('invalid date','Invalid datetime')

    df['mobile'] = (
    df['mobile']
      .str.replace(r'[\s\-()]', '', regex=True)   
      .str.replace(r'^\+?91', '', regex=True)     
      .str.replace(r'\D', '', regex=True)         
      .str[-10:]                                   
     )

    df["priority"] = df["priority"].str.lower().str.title().str.replace(' ','Medium').str.replace('Urgent','High')

    df['paid_amount'] = df['paid_amount'].str.replace(r'₹|Rs\.|\$','', regex=True)

    df["request_datetime"] = pd.to_datetime(
        df["request_datetime"], 
        format="mixed",
        dayfirst=True,
        errors="coerce")
    df["request_datetime"] = df["request_datetime"].fillna("Invalid datetime")
    df["completion_datetime"] = pd.to_datetime(
            df["completion_datetime"], 
            format="mixed",
            dayfirst=True,
            errors="coerce")

    df = df[df['mobile'].str.len() == 10]
    df["status"]=df["status"].str.title()
    

    numeric_columns = [
        "maintenance_cost",
        "resident_rating",
        "paid_amount"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )
    df["maintenance_cost"] = df["maintenance_cost"].apply(
    lambda x: "Invalid cost" if x < 0 else x
    )
    df["resident_rating"] = df["resident_rating"].apply(
        lambda x: "Invalid rating" if x < 0 else x
        )
    df["paid_amount"] = df["paid_amount"].apply(
            lambda x: "Invalid cost" if x < 0 else x
            )

    duplicate_count = df.duplicated().sum()

    df = df.drop_duplicates()

    df = df.reset_index(drop=True)

    logger.info(f"Removed {duplicate_count} duplicates")

    logger.info("Data Cleaning Completed")
    return df