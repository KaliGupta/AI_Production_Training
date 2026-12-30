from langchain.tools import tool

@tool
def calculate_basic_salary(basic_salary: float) -> dict:
    """validate & return employee basic salary"""
    if(basic_salary < 0):
        raise ValueError("Basic salary cannot be negative")

    return{
        "basic_salary" : round(basic_salary , 2)
    }


@tool
def calculate_hra(basic_salary: float , HRA: float) -> dict:
    """validate & return hra"""
    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative")
    if HRA < 0 or HRA > 100:
        raise ValueError("hra cannot be negative and greater than 100")
    result = (basic_salary * HRA)/100
    return {
        "HRA" : round(result , 2)
    }

@tool
def calculate_da(basic_salary:float , DA:float) -> dict:
    """validate and return DA"""
    if basic_salary < 0:
            raise ValueError("Basic salary cannot be negative")
    if DA < 0 or DA > 100:
            raise ValueError("DA cannot be negative and greater than 100")
    result = (basic_salary * DA)/100

    return{
         "DA": round(result , 2)
    }

@tool
def calculate_gross_salary(basic_salary:float , DA:float , HRA:float , gross_salary:float) -> dict:
      """validate and return gross salary"""
      if basic_salary < 0:
            raise ValueError("Basic salary cannot be negative")
      if DA < 0 or DA > 100:
            raise ValueError("DA cannot be negative and greater than 100")
      if HRA < 0 or HRA > 100:
            raise ValueError("hra cannot be negative and greater than 100")
    
      
      gross_salary = (basic_salary + DA + HRA)

      return{
          "basic_salary" : round(basic_salary , 2),
          "DA": round(DA , 2),
          "HRA": round(HRA , 2),
          "gross_salary" : round(gross_salary , 2)
     }

@tool
def calculate_net_salary(net_salary:float , gross_salary:float ,pf:float , tax:float ):
     """validate and return net salary""" 

     if pf < 0 or tax < 0:
         raise ValueError("PF & TAX cannot be negative and greater than 100")
     deduction = round((pf + tax),2)

     if gross_salary < 0:
          raise ValueError("gross salary cannot be negative")

     result = net_salary - deduction

     return{
          "net_salary": round(result , 2)
     }
          



     