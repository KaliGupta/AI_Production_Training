import json
import pandas as pd
from config.database import base, engine

from config.settings import (
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR
)

from config.logging_config import logger

def save_cleaned_data(
        employees,
        departments,
        salaries,
        consolidated
):

    employees.to_csv(
        CLEANED_DIR / "employees_cleaned.csv",
        index=False
    )

    departments.to_csv(
        CLEANED_DIR/ "departments_cleaned.csv",
        index=False
    )

    salaries.to_csv(
        CLEANED_DIR/ "salaries_cleaned.csv",
        index=False
    )

    consolidated.to_csv(
        CLEANED_DIR/ "consolidated_cleaned.csv",
        index=False
    )

    logger.info("Cleaned CSV Files generated")

def save_rejected_data(
        employees,
        departments,
        salaries
):

    employees.to_csv(
        REJECTED_DIR/ "employees_rejected.csv",
        index=False
    )

    departments.to_csv(
        REJECTED_DIR/ "departments_rejected.csv",
        index=False
    )

    salaries.to_csv(
        REJECTED_DIR/ "salaries_rejected.csv",
        index=False
    )

    logger.info("Rejected CSV Files generated")


def save_reports(reports):

    for report_name, dataFrame in reports.items():

        dataFrame.to_csv(
            REPORTS_DIR / f"{report_name}.csv",
            index=False
        )

    logger.info("Analytical reports generated")

def save_summary(summary):

    with open(
        REPORTS_DIR / "etl_summary.json",
        "w",
        encoding="utf-8"
    )as file:

        json.dump(
            summary,
            file,
            indent=4
        )

def load_into_database(
        employees,
        departments,
        salaries
):

    logger.info("Loading data into MySQL")
    base.metadata.create_all(bind=engine)
    employees_columns = [
        "employee_id",
        "employee_name",
        "department_id",
        "gender",
        "joining_date",
        "experience"
    ]

    department_columns = [
        "department_id",
        "department_name",
        "location",
        "department_budget"
    ]

    salary_columns = [
        "salary_id",
        "employee_id",
        "basic_salary",
        "bonus",
        "deduction",
        "salary_date",
        "gross_salary",
        "annual_salary",
        "salary_category",
        "net_salary"
    ]

    employee_data = employees[
        employees_columns
    ].copy()

    department_data = departments[
        department_columns
    ].copy()

    salary_data = salaries[
        salary_columns
    ].copy()


    employee_data["joining_date"] = (
        employee_data["joining_date"].dt.date
    )

    salary_data["salary_date"] = (
        salary_data["salary_date"].dt.date
    )

    with engine.begin() as connection:

        # connection.exec_driver_sql(
        #     "DELETE FROM salaries"
        # )

        # connection.exec_driver_sql(
        #     "DELETE FROM employee"
        # )

        # connection.exec_driver_sql(
        #     "DELETE FROM departments"
        #  )

        department_data.to_sql(
            name = "departments",
            con = connection,
            if_exists="append",
            index=False
        )

        employee_data.to_sql(
            name = "employees",
            con = connection,
            if_exists="append",
            index=False
        )

        salary_data.to_sql(
             name = "salaries",
             con = connection,
            if_exists="append",
             index=False
        )

    logger.info("Database loading Completed")

    return{
        "employees":len(employee_data),
        "departments":len(department_data),
        "salaries":len(salary_data)
    }







    