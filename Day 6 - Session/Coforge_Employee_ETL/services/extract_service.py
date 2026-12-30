import pandas as pd
from config.settings import DATA_DIR
from config.logging_config import logger

def extract_data():


    logger.info("Data extraction started")

    employees_df = pd.read_csv(DATA_DIR / "employees.csv",  dtype="string")

    department_df = pd.read_csv(DATA_DIR / "departments.csv", dtype="string")

    salary_df = pd.read_csv(DATA_DIR / "salaries.csv" , dtype="string")

    logger.info(f"Employees extracted: {len(employees_df)}")

    logger.info(f"Department extracted: {len(department_df)}")

    logger.info(f"Salary extracted: {len(salary_df)}")

    return employees_df , department_df , salary_df