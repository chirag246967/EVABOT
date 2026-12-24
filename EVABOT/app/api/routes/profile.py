from fastapi import APIRouter, Depends

from app.api.dependencies import get_current_employee
from app.api.models.employee import EmployeeProfile

router = APIRouter()


@router.get("/me/profile", response_model=EmployeeProfile)
def get_my_profile(
    current_employee: EmployeeProfile = Depends(get_current_employee),
):
    """
    Return the profile of the currently authenticated employee.
    """
    return current_employee