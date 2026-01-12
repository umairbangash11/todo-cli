# Quickstart Guide: Authentication Endpoints

## Setup

1. Install dependencies:
```bash
pip install fastapi uvicorn python-jose[cryptography] passlib[bcrypt] python-dotenv
```

2. Set environment variables:
```bash
export BETTER_AUTH_SECRET="your-super-secret-key-change-in-production"
```

3. Ensure your database is configured and accessible

## API Endpoints

### User Registration
```bash
curl -X POST "http://localhost:8000/api/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "SecurePassword1!"
  }'
```

### User Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePassword1!"
  }'
```

### Get User Profile
```bash
curl -X GET "http://localhost:8000/api/auth/me" \
  -H "Authorization: Bearer ACCESS_TOKEN"
```

### Update User Profile
```bash
curl -X PUT "http://localhost:8000/api/auth/me" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -d '{
    "email": "newemail@example.com",
    "first_name": "Jane",
    "last_name": "Smith"
  }'
```

## Error Handling

- 400: Bad Request (malformed request)
- 401: Unauthorized (invalid credentials or expired token)
- 403: Forbidden (insufficient permissions)
- 404: Not Found (resource doesn't exist)
- 409: Conflict (email already exists)
- 422: Validation Error (request validation failed)
- 423: Locked (account temporarily locked)
- 500: Internal Server Error (unexpected error)

## Validation Requirements

Passwords must meet these requirements:
- At least 8 characters long
- Contains at least one uppercase letter
- Contains at least one lowercase letter
- Contains at least one digit
- Contains at least one special character (!@#$%^&*(),.?":{}|<>)