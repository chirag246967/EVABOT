# EVABOT – Employee Profile API

A FastAPI-based enterprise API skeleton developed as part of the EVABOT Phase 1 learning program.

The Week 1 increment focuses on building a maintainable API foundation with employee profile retrieval, health monitoring, Pydantic data contracts, automated testing, and a documented debugging exercise.

## 1. Project Objectives

- Build a FastAPI application with a clean, modular architecture.
- Implement an API health-check endpoint.
- Implement an authenticated employee profile endpoint.
- Use synthetic employee records for development and testing.
- Define and validate API response contracts using Pydantic.
- Implement automated tests using pytest.
- Record a practical debugging exercise.
- Follow Git branching and pull request review practices.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API framework |
| Pydantic | Data validation and response contracts |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |
| HTTPX | API test client dependency |
| Git | Version control |

## 3. Project Structure

```text
week-01-employee-profile-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   └── api/
│       ├── __init__.py
│       ├── dependencies.py
│       │
│       ├── data/
│       │   ├── __init__.py
│       │   └── employee.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   └── employee.py
│       │
│       ├── routes/
│       │   ├── __init__.py
│       │   ├── health.py
│       │   └── profile.py
│       │
│       └── services/
│           ├── __init__.py
│           └── employee_service.py
│
├── tests/
│   ├── test_health.py
│   └── test_profile.py
│
├── docs/
│   └── debugging-log.md
│
├── pytest.ini
├── requirements.txt
└── README.md
```

## 4. Implemented API Endpoints

### Health Check

**Endpoint:** `GET /health`

Checks whether the API service is running.

Example response:

```json
{
  "status": "healthy",
  "service": "evabot-employee-profile-api",
  "version": "1.0.0"
}
```

### Employee Profile

**Endpoint:** `GET /me/profile`

Returns the profile of the employee identified by the current mock authentication mechanism.

Request header:

```http
X-Employee-ID: EMP1001
```

Example response:

```json
{
  "employee_id": "EMP1001",
  "first_name": "John",
  "last_name": "Smith",
  "email": "john.smith@example.com",
  "department": "Information Technology",
  "designation": "Software Engineer",
  "employment_status": "Active"
}
```

### Authentication and Error Handling

| Scenario | HTTP Status |
|---|---:|
| Valid employee ID | 200 |
| Missing employee ID header | 401 |
| Unknown employee ID | 404 |

**Security note:** The `X-Employee-ID` header is a mock authentication mechanism used for this learning exercise. It is not production-grade authentication because clients can supply their own employee IDs. A production implementation should use verified identity and token-based authentication, with appropriate authorization checks.

## 5. Application Architecture

The application follows a modular separation of responsibilities:

- **Routes:** Handle incoming HTTP requests and responses.
- **Dependencies:** Handle the current mock employee identification.
- **Models:** Define and validate employee profile contracts.
- **Services:** Implement employee retrieval logic.
- **Data

## 6. Test Results

The application currently has 9 automated tests covering:

- Health and root endpoints
- Employee profile retrieval
- Authentication validation
- Unknown employee handling
- Pydantic email validation
- API response contract
- Employee service lookup and regression testing

**Latest test execution:** 9 passed.

- **Data:** Stores synthetic employee records for development and testing.

## 7. Local Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git

### Create a virtual environment

From the project directory:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## 8. API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 9. Running Automated Tests

Run tests from the project directory:

```bash
pytest -v
```

### Test Coverage

The current test suite covers:

- Health endpoint response.
- Root endpoint response.
- Successful employee profile retrieval.
- Missing authentication.
- Invalid employee ID.
- Employee profile response contract.
- Invalid email validation.
- Unknown employee lookup.
- Employee service regression testing.

**Latest verified result: 9 passed.**

## 10. Debugging Exercise

An intentional defect was introduced in the employee service to demonstrate troubleshooting and regression testing.

### Problem

The employee service returned a hardcoded employee record instead of retrieving the employee requested by the client.

### Root Cause

The service ignored its `employee_id` input parameter.

### Resolution

Restored the dynamic lookup:

```python
return EMPLOYEES.get(employee_id)
```

### Verification

- Reproduced the issue through automated tests.
- Identified and corrected the hardcoded employee lookup.
- Added a regression test to verify employee-specific retrieval.
- Executed the test suite again.

Final result: 9 tests passed.

Detailed debugging notes are maintained in `docs/debugging-log.md`.

## 11. Git Branching and Review Workflow

The repository follows a feature-branch workflow.

### Branches

- `main` – Stable integration branch.
- `week-01/employee-profile-api` – Week 1 implementation branch.

### Development workflow

1. Create a weekly branch from the latest `main`.
2. Implement the assigned increment.
3. Run automated tests.
4. Commit changes using meaningful commit messages.
5. Push the branch to GitHub.
6. Create a Pull Request targeting `main`.
7. Review and merge the Pull Request after approval.

Example commands:

```bash
git status
git add .
git commit -m "feat: implement employee profile API"
git push -u origin week-01/employee-profile-api
```

## 12. Security and Future Enhancements

This Week 1 increment uses in-memory synthetic employee data and a mock authentication mechanism.

Potential future improvements include:

- Token-based authentication and authorization.
- Database-backed employee records.
- Centralized exception handling.
- Structured logging and monitoring.
- API versioning.
- Expanded integration and security tests.
- Employee policy management as a future extension.

These enhancements are outside the current Week 1 implementation scope.

## 13. Project Summary

The Week 1 increment establishes the initial EVABOT API foundation through:

- Modular FastAPI architecture.
- Health monitoring endpoint.
- Employee profile endpoint.
- Pydantic response validation.
- Synthetic employee records.
- Automated testing.
- Documented debugging and regression testing.
- Git branching and pull request workflow.

**Project:** EVABOT – Employee Profile API  
**Phase:** Phase 1  
**Increment:** Week 1  
**Status:** Implementation and testing completed; pull request review pending.