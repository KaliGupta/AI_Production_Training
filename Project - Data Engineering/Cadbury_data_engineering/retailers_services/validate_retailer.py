from config.logging_config import logger
import pandas as pd

def add_rejection_reason(df , condition , reason):

    condition = condition.fillna(False)

    df.loc[condition,"rejected_reason"] +=(
        reason + ';'
    )

def seprate_records(df):

    valid_records = df[
        df["rejected_reason"]== ""
        ].copy()

    rejected_records = df[
        df["rejected_reason"] != ""
    ].copy()

    valid_records = valid_records.drop(
        columns = ["rejected_reason"]
    )
    return valid_records , rejected_records

def rejected_duplicates(df , column , reason):

    valid_rows = df[
        df["rejected_reason"] == ""
    ]

    duplicated_indexes = valid_rows[
        valid_rows.duplicated(
            subset=column,
            keep="first"
        )
    ].index

    df.loc[
        duplicated_indexes,
        "rejected_reason"
    ] += reason + ';'


def valid_retailer(df):

    logger.info("Validating retailer dataset")

    df = df.copy()

    df["rejected_reason"] = ""

    valid_id = df["inventory_id"].str.fullmatch(
        r"R\d{3}",
        na=False
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "Invalid Retailer ID"
    )

    valid_id = (df["retailer_id"].duplicated())

    add_rejection_reason(
        df,
        valid_id,
        "Duplicate Retailer ID"
    )

    Invalid_name = (
        df["retailer_name"].isnull()
    )

    add_rejection_reason(
        df,
        Invalid_name,
        "Invalid retailer name"
    )

    valid_contact_no = (
       df["contact_number"].str.fullmatch(
           r"\d{10}",
           na = False
       )
    )

    add_rejection_reason(
        df,
        ~valid_contact_no,
        "Invalid Contact No"
    )

    valid_region = (
        df["region"].isin(['north' , 'west' , 'south' , 'east'])
    )

    add_rejection_reason(
        df,
        ~valid_region,
        "Invalid region"
    )

    valid_registration_date = pd.to_datetime(
        df["registration_date"],
        errors="coerce"
    ).notna()

    add_rejection_reason(
        df,
        ~valid_registration_date,
        "Invalid Registration date"
    )

    valid_city = (
        df['city'].notna()
    )

    add_rejection_reason(
        df,
        ~valid_city,
        "Invalid city name"
    )

    valid_state = (
        df['state'].notna()
    )

    add_rejection_reason(
        df,
        ~valid_state,
        "Invalid state"
    )

    return seprate_records(df)