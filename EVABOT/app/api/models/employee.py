from pydantic import BaseModel, ConfigDict, EmailStr


class EmployeeProfile(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    employee_id: str
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    designation: str
    employment_status: str