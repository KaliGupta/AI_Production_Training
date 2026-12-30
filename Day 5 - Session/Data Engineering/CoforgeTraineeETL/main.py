from services.extract_data import extract_data
import pandas as pd
from services.explore_data import explore_data
from services.clean_data import clean_data
from services.validate_data import validate_data
from services.transform_data import transform_data
from services.save_data import save_data
from services.load_data import load_data
from config.logger import logger

def main():

    try:
        logger.info("ETL Pipeline Started")
        print("Coforge Trainee Performance ETL")
        # Step 1: Explain raw data
        df= extract_data("data/trainees.csv")
        # explore raw data
        explore_data(df)
        #clean raw data
        cleaned_df =clean_data(df)
        # validate clean data
        validated_df = validate_data(cleaned_df)

        if validated_df.empty:
            logger.warning("No valid records available")
            print("No valid records available")
            
        # transform validate data
        transform_df = transform_data(validated_df)
        # save data 
        save_data(transform_df)

        load_data(transform_df)

        logger.info("ETL pipeline completed")
        print("ETL Pipeline Completed Successfully")

    except FileNotFoundError:
        logger.exception("CSV File not found")


    except Exception as error:
        logger.exception("ETL Pipeline Failed")

        print("Error:",error)

# Application Endpoint
if __name__ == "__main__":
   main()

