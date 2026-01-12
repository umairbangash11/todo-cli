# Research Findings: Authentication Endpoints Implementation

## Decision: Fix password validation in UserCreate model
**Rationale:** The current implementation raises ValueError in the `__init__` method of the `UserCreate` Pydantic model, which causes a 500 Internal Server Error instead of proper 422 validation response. This needs to be converted to a Pydantic validator that will produce the expected 422 response.

**Technical Details:**
- Current location: `backend/src/api/auth.py` line 49-65 in `UserCreate.__init__`
- Issue: Manual validation raises `ValueError` instead of using Pydantic validators
- Solution: Use Pydantic's `@field_validator` decorator (Pydantic v2) to validate password strength
- Expected behavior: Invalid password should return 422 Unprocessable Entity, not 500 Internal Server Error

**Alternatives considered:**
1. Keep current approach with manual validation - Rejected because it causes 500 errors instead of proper 422 responses
2. Use Pydantic v1 `@validator` decorator - Rejected because project appears to use Pydantic v2 (based on modern syntax)
3. Move validation to the route handler - Rejected because validation should happen at the model level

## Decision: Update password examples in documentation
**Rationale:** The spec shows example passwords that may not meet the validation requirements. Need to ensure examples use valid passwords with special characters.

**Technical Details:**
- Current example: "SecurePassword123!" (already meets requirements)
- Need to verify all API examples show valid password formats
- Update any example that doesn't meet the special character requirement

## Decision: Use Pydantic v2 field validators
**Rationale:** Based on the project structure and modern FastAPI usage, the project is likely using Pydantic v2. We'll use the `@field_validator` decorator to properly validate the password field.

**Technical Details:**
- Import: `from pydantic import field_validator`
- Decorator: `@field_validator('password')`
- Function: Call `validate_password_strength()` and raise ValueError if validation fails
- Result: FastAPI will automatically convert ValueError in validator to 422 response