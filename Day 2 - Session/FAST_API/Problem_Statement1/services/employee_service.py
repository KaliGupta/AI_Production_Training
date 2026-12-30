from sqlalchemy.orm import Session
from models.employee_model import EmployeeLeave

# 1. Apply for leave
def apply_leave(db:Session, leave_data):
    new_leave = EmployeeLeave(
        emp_id=leave_data.emp_id,
        employee_name=leave_data.employee_name,
        department=leave_data.department,
        leave_type=leave_data.leave_type,
        number_of_days=leave_data.number_of_days
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return new_leave

# 2. RetrieveLeave by ID
def RetrieveLeaveById(db: Session, LeaveId: int):
    return db.query(EmployeeLeave).filter(
        EmployeeLeave.leave_id == LeaveId
    ).first()

# 3. Retrieve all leave request
def get_all_leaves(db: Session):
    return db.query(EmployeeLeave).all()
    
# 4. Delete leave
def delete_leave(db: Session, leave_id: int):
    leave = (
        db.query(EmployeeLeave)
        .filter(EmployeeLeave.leave_id == leave_id)
        .first()
    )

    if not leave:
        return {"message": "Leave request not found"}

    db.delete(leave)
    db.commit()

    return {
        "message": "Leave request deleted successfully"
    }

# 5. Update leave approval status
def update_leave_status(
    db: Session,
    leave_id: int,
    approval_status: str
):
    leave = (
        db.query(EmployeeLeave)
        .filter(EmployeeLeave.leave_id == leave_id)
        .first()
    )

    if not leave:
        return {"message": "Leave request not found"}
    leave.approval_status = approval_status

    db.commit()
    db.refresh(leave)

    return leave