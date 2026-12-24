
import pytest
from pydantic import ValidationError
from fastapi.testclient import TestClient

from app.main import app
from app.api.models.employee import EmployeeProfile
from app.api.services.employee_service import get_employee_by_id

client = TestClient(app)


def test_get_employee_profile():
    response = client.get(
        "/me/profile",
        headers={"X-Employee-ID": "EMP1001"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["employee_id"] == "EMP1001"
    assert data["email"] == "john.smith@example.com"
    assert data["department"] == "Information Technology"


def test_profile_without_authentication():
    response = client.get("/me/profile")

    assert response.status_code == 401


def test_profile_with_invalid_employee():
    response = client.get(
        "/me/profile",
        headers={"X-Employee-ID": "EMP9999"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"


def test_profile_response_contract():
    response = client.get(
        "/me/profile",
        headers={"X-Employee-ID": "EMP1001"},
    )

    assert response.status_code == 200

    expected_fields = {
        "employee_id",
        "first_name",
        "last_name",
        "email",
        "department",
        "designation",
        "employment_status",
    }

    assert set(response.json().keys()) == expected_fields


def test_employee_model_rejects_invalid_email():
    with pytest.raises(ValidationError):
        EmployeeProfile(
            employee_id="EMP1004",
            first_name="Test",
            last_name="User",
            email="invalid-email",
            department="IT",
            designation="Developer",
            employment_status="Active",
        )


def test_employee_service_returns_none_for_unknown_employee():
    employee = get_employee_by_id("EMP9999")

    assert employee is None

def test_employee_service_returns_requested_employee():
    employee = get_employee_by_id("EMP1002")

    assert employee is not None
    assert employee["employee_id"] == "EMP1002"