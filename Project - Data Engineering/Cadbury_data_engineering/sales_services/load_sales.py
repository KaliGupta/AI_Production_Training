from config.database import engine
 
 
def load_sales(
    valid_sales,
    rejected_sales,
    consolidated_sales
):
 
    with engine.begin() as connection:
 
        valid_sales.to_sql(
            name="sales",
            con=connection,
            if_exists="replace",
            index=False
        )
 
        rejected_sales.to_sql(
            name="rejected_sales",
            con=connection,
            if_exists="replace",
            index=False
        )
 
        consolidated_sales.to_sql(
            name="consolidated_sales",
            con=connection,
            if_exists="replace",
            index=False
        )
 
    print("Sales loaded successfully")
