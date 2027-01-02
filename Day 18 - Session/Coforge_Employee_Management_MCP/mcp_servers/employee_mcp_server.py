from mcp.server.fastmcp import FastMCP
from data.employee_data import employees

# Create the MCP server
mcp = FastMCP(
    "Coforge Employee Management Server",
    host="127.0.0.1",
    port=8001
)

# MCP Tool 1: GET Employee details

@mcp.tool()
def get_employee_details(emp_id : int) -> dict:
    """Retrieve employee details using employee ID."""

    employee = employees.get(emp_id)

    if employee is None:

        return{
            "error":"Employee not found"
        }

    return{
        "employee_id": emp_id,
        "name": employee["name"],
        "department": employee["department"],
        "designation": employee["designation"]
    }


# MCP Tool 2: GET Leave Balance

@mcp.tool()
def get_leave_balance(emp_id: int) -> dict:
    """Retrieve employee leave balance using employee ID."""

    employee = employees.get(emp_id)

    if employee is None:

        return{
            "error": "Employee not found"
        }

    available_leaves = (
        employee["total_leaves"]-
        employee["used_leaves"]
    )

    return {
        "employee_id":emp_id,
        "name": employee["name"],
        "total_leaves": employee["total_leaves"],
        "used_leaves": employee["used_leaves"],
        "available_leaves": available_leaves
    }

# MCP Tool 3: Get Salary Details

@mcp.tool()
def get_salary_details(emp_id: int) -> dict:
    """Retrieve employee salary details using employee ID."""

    employee = employees.get(emp_id)

    if employee is None:

        return{
            "error": "Employee not found"
        }

    annual_salary = employee["salary"] * 12

    return{
        "employee_id":emp_id,
        "name": employee["name"],
        "monthly_salary": employee["salary"],
        "annual_salary": annual_salary
    }


# START the MCP Server

if __name__ == "__main__":

    mcp.run(transport="streamable-http")

