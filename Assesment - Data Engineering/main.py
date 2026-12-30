from services.extract import extract_data
from services.explore import explore_data
from services.clean import clean_data
from services.transformation import transform_data
from services.validate import validate_data

extraction = extract_data()
# print(extraction)

exploration = explore_data(extraction)
# print(exploration)

cleaning = clean_data(extraction)
print(cleaning)

# validate = validate_data(cleaning)
# # print(validate)

# transformation = transform_data(cleaning)
# print(transformation)