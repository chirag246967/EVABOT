# Week 1 – Debugging Exercise

## Exercise: Incorrect Employee Profile Retrieval

### 1. Problem
The employee service returned the same employee record regardless of the employee ID supplied in the request.

### 2. Reproduction
Introduced an intentional defect in `get_employee_by_id()` by using a hardcoded employee ID instead of the requested employee ID.

### 3. Root Cause
The service function ignored its input parameter and always retrieved the same employee record.

### 4. Resolution
Restored the dynamic dictionary lookup:

`EMPLOYEES.get(employee_id)`

### 5. Regression Test
Added a test to verify that requesting a specific employee ID returns the matching employee record.

### 6. Verification
Executed `pytest -v` after fixing the issue.

Result: [Insert actual passing test count] tests passed.

### 7. Learning
- Reproducing a defect helps isolate its root cause.
- Unit tests can identify incorrect service-layer behaviour.
- Regression tests prevent previously discovered bugs from returning.
- Service functions should use their input parameters rather than hardcoded values.