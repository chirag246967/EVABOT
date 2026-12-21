from app.api.data.employee import EMPLOYEES


def get_employee_by_id(employee_id: str) -> dict | None:
    """
    Retrieve an employee using their employee ID.

    Returns None if the employee does not exist.
    """
    return EMPLOYEES.get(employee_id)