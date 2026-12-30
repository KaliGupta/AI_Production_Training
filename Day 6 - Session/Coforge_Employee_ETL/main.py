import os
from config.logging_config import logger
from models.employee import Employee
from models.department import Department
from services.extract_service import extract_data
from services.exploration_service import explore_data
from services.cleaning_service import clean_employees, clean_departments,clean_salaries
from services.validation_service import (
    validate_department,
    validate_employees,
    validate_salaries
)
from services.transformation_service import(transform_employees, transform_salaries,
                                            merge_dataset)

from services.load_service import load_into_database

from config.database import engine
from config.database import base
from services.analytics_service import generate_analytics

base.metadata.create_all(bind=engine)
employees, departments, salaries=extract_data()

df = explore_data(employees,"employee")
 
# cleaned_employees=clean_employees(df=employees)
# cleaned_departments=clean_departments(df=departments)
# cleaned_salaries=clean_salaries(df=salaries)
 
# print(f"\n {cleaned_employees}")
# print(f"\n {cleaned_departments}")
# print(f"\n {cleaned_salaries}")
 
# validated_department , rejected_department =validate_department(cleaned_departments)
# validated_employees , rejected_employees =validate_employees(
#     cleaned_employees,
#     validated_department
# )
# validated_salaries , rejected_salaries =validate_salaries(
#     cleaned_salaries,
#     validated_employees
# )
 
# print(validated_employees)
# print(validated_department)
# print(validated_salaries)
 
# transformed_employee=transform_employees(validated_employees)
# transformed_salaries=transform_salaries(validated_salaries)

 
# print(transformed_employee)
# print(transformed_salaries)

# consolidated_df = merge_dataset(
#     transformed_employee , validated_department , transformed_salaries
# )


# # load_df = load_into_database(
# #     transformed_employee , validated_department , transformed_salaries
# # )


# analytic_df = generate_analytics(transformed_salaries ,transformed_employee , validated_department )
# for key, value in analytic_df.items():
#     print(key)
#     print(value)


