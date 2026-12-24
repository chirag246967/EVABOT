from fastapi import Header, HTTPException, status

from app.api.models.employee import EmployeeProfile
from app.api.services.employee_service import get_employee_by_id


def get_current_employee(
    x_employee_id: str | None = Header(default=None),
) -> EmployeeProfile:

    if not x_employee_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Employee authentication is required",
        )

    employee = get_employee_by_id(x_employee_id)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found",
        )

    return EmployeeProfile(**employee)