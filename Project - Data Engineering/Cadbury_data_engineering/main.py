from product_services.extraxt_service import extract_data 
from product_services.explore_service import explore_data
from product_services.clean_service import clean_product
from product_services.validation_service import validate_product
from product_services.load_service import load_into_database , save_clean_data , save_rejected_data
from product_services.transform_service import transform_product
from retailers_services.extarct_retailer import extract_data
from retailers_services.explore_retailer import explore_data
from retailers_services.clean_retailer import clean_data
from retailers_services.validate_retailer import valid_retailer 
from retailers_services.transform_retailer import transform_data
from retailers_services.load_retailer import load_data , save_clean_data , save_rejected_data
from inventory_services.extract_inventory import extract_inventory_data
from sales_services.extract_sales import extract_data
from inventory_services.explore_inventory import explore_data 
from inventory_services.clean_inventory import clean_data
from inventory_services.validate_inventory import valid_inventory
from inventory_services.transform_inventory import transform_inventory_data
from inventory_services.load_inventory import load_data , save_rejected_data , save_clean_data
import pandas as pd

# extract_product_data = extract_data()
# # print(extract_product_data)

# explore_product_data = explore_data(df=extract_product_data ,dataset_name = "Product")
# # print(explore_product_data)

# clean_product_data = clean_product(extract_product_data)
# # print(clean_product_data)

# validate_product_data , rejected_product_data = validate_product(clean_product_data)
# print(validate_product_data)

# transform_product_data = transform_product(validate_product_data)
# print(transform_product_data)

# load_product_data = load_into_database(transform_product_data)
# print(load_product_data)

# save_cleaned_product_data = save_clean_data(validate_product_data)

# save_rejected_product_data = save_rejected_data(rejected_product_data)


# extract_retailer_data = extract_data()
# # print(extract_retailer_data)

# explore_retailer_data = explore_data(extract_retailer_data)
# # print(explore_retailer_data)

# clean_retailer_data = clean_data(extract_retailer_data)
# print(clean_retailer_data)

# validate_retailer_data , rejected_retailer_data = valid_retailer(clean_retailer_data)
# print(validate_retailer_data)

# save_clean_retailer_data = save_clean_data(validate_retailer_data)
# print(save_clean_retailer_data)

# save_rejected_retailer_data = save_rejected_data(rejected_retailer_data)
# print(save_rejected_retailer_data)

# transform_retailer = transform_data(validate_retailer_data)
# print(transform_retailer)

# load_retailer_data = load_data(transform_retailer)
# print(load_retailer_data)


extract_inventory_data = extract_inventory_data()
# print(extract_inventory_data)

# extract_sales_data = extract_data()
# print(extract_sales_data)

# explore_inventory_data = explore_data(extract_inventory_data)
# print(explore_inventory_data)

# genrate_inventory_data = save_exploration_data(explore_inventory_data)


clean_inventory_data = clean_data(extract_inventory_data)
# print(clean_inventory_data)

valid_inventory_data , rejected_inventory_data = valid_inventory(clean_inventory_data)
# print(rejected_inventory_data)

transform_inventory_data = transform_inventory_data(valid_inventory_data)
# print(transform_inventory_data)

save_clean_inventory_data = save_clean_data(valid_inventory_data)
print(save_clean_inventory_data)

