from langchain.tools import tool

def monthly_charges(place):

    location = place.lower().replace(" ","")

    if location == "Greater_Noida":
        return 2500
    else :
        return 3500

@tool
def calculate_bus_charge(place:str) -> int:
    """calculate_bus_charge"""
    return monthly_charges(place)

@tool
def calculate_cab_charge(place:str) -> int:
    """calculate_cab_charge"""
    return monthly_charges(place)

@tool
def campus_information() -> str:
    """return_campus_infomation"""
    return "greater_noida"