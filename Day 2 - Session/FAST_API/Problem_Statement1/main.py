from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError

from config.database import Base, engine, sessionlocal
from models.employee_model import EmployeeLeave
from schemas.employee_schema import (
    LeaveCreate,
    LeaveUpdateStatus,
    LeaveResponse
)
from services import employee_service as service

app = FastAPI(
    title="Employee Leave Management System",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Employee Leave Management System"
    }


# 1. Retrieve All Leave Requests
@app.get(
    "/leaves",
    response_model=list[LeaveResponse]
)
def GetAllLeaves():

    db = sessionlocal()

    try:
        leaves = service.get_all_leaves(db)
        return leaves

    finally:
        db.close()


# 2. Retrieve Leave By Id
@app.get(
    "/leaves/{id}",
    response_model=LeaveResponse
)
def GetLeaveById(leaveId: int):

    db = sessionlocal()

    try:
        leave = service.RetrieveLeaveById(db, leaveId)

        if leave is None:
            raise HTTPException(
                status_code=404,
                detail="Leave request not found"
            )

        return leave

    finally:
        db.close()


# 3. Apply For Leave
@app.post(
    "/leaves",
    response_model=LeaveResponse,
    status_code=201
)
def ApplyLeave(leave: LeaveCreate):

    db = sessionlocal()

    try:
        new_leave = service.apply_leave(
            db,
            leave
        )

        return new_leave

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Leave request already exists"
        )

    finally:
        db.close()


# 4. Update Approval Status
@app.put(
    "/leaves/{id}",
    response_model=LeaveResponse
)
def UpdateLeaveStatus(
    leaveId: int,
    leave: LeaveUpdateStatus
):

    db = sessionlocal()

    try:
        updated_leave = service.update_leave_status(
            db,
            leaveId,
            leave
        )

        if updated_leave is None:
            raise HTTPException(
                status_code=404,
                detail="Leave request not found"
            )

        return updated_leave

    finally:
        db.close()


# 5. Delete Leave Request
@app.delete("/leaves/{id}")
def DeleteLeave(leaveId: int):

    db = sessionlocal()

    try:
        leave = service.delete_leave(
            db,
            leaveId
        )

        if leave is None:
            raise HTTPException(
                status_code=404,
                detail="Leave request not found"
            )

        return {
            "message": "Leave request deleted successfully"
        }

    finally:
        db.close()