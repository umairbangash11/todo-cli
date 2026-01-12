# Real Authentication Endpoints Specification

## 1. Intent
Build production-ready authentication endpoints that implement secure user registration, login, logout, password reset, and profile management functionality with proper validation, error handling, and security measures.

## 2. Target Users
- New users signing up for the todo application
- Existing users logging in to access their tasks
- Users managing their account information and security
- System administrators monitoring authentication activity

## 3. Scope

### 3.1 In Scope
- User registration with email and password validation
- Secure login with JWT token issuance
- Logout functionality to invalidate sessions
- Password reset mechanism with email verification
- User profile retrieval and update
- Email verification workflow
- Account deletion functionality
- Proper input validation and sanitization
- Rate limiting for security
- Session management
- Secure password hashing
- Account lockout after failed attempts

### 3.2 Out of Scope (Non-Goals)
- OAuth integrations (Google, Facebook, etc.)
- Two-factor authentication (to be implemented later)
- Social media login providers
- Biometric authentication
- Advanced fraud detection mechanisms
- Custom authentication providers beyond JWT

## 4. Functional Specifications

### 4.1 User Registration Requirements
- Accept email and password inputs
- Validate email format and uniqueness
- Validate password strength (minimum length, complexity)
- Hash passwords securely using bcrypt or similar
- Store user data in the database
- Return JWT tokens upon successful registration
- Send verification email after registration
- Prevent duplicate email registrations

### 4.2 User Login Requirements
- Accept email and password inputs
- Verify credentials against stored hash
- Return JWT access and refresh tokens
- Track failed login attempts
- Implement account lockout after configurable number of failures
- Support both JSON and form data input
- Return appropriate error messages without revealing account existence

### 4.3 Session Management
- Issue short-lived access tokens and longer refresh tokens
- Implement token refresh functionality
- Handle token expiration gracefully
- Support secure logout that invalidates tokens
- Store refresh tokens in secure HttpOnly cookies or secure storage

### 4.4 Password Reset
- Initiate password reset via email verification
- Generate secure reset tokens with expiration
- Validate reset tokens before allowing password changes
- Require new password validation
- Notify user of password change

### 4.5 Profile Management
- Allow users to view their profile information
- Enable users to update profile details (name, email, etc.)
- Support changing password with current password verification
- Allow account deletion with proper verification

## 5. REST API Specification

### 5.1 Base Path
`/api/auth`

### 5.2 Authentication Endpoints

#### POST /api/auth/register
**Description**: Register a new user account

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!",
  "name": "John Doe"
}
```

**Validation**:
- Email: required, valid format, unique
- Password: required, minimum 8 characters, contains uppercase, lowercase, number, and special character
- Name: optional, maximum 100 characters

**Response Codes**:
- `201 Created`: User successfully registered
- `400 Bad Request`: Invalid input data
- `409 Conflict`: Email already exists
- `422 Unprocessable Entity`: Validation errors

**Success Response (201)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "dGhpcyBpcyBhIHJlZnJlc2ggdG9rZW4=",
  "token_type": "bearer",
  "user": {
    "id": "user123",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2023-01-01T00:00:00Z"
  }
}
```

**Error Response (400)**:
```json
{
  "detail": "Invalid email format"
}
```

#### POST /api/auth/login
**Description**: Authenticate user and return JWT tokens

**Request Body**:
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response Codes**:
- `200 OK`: Successful authentication
- `400 Bad Request`: Missing required fields
- `401 Unauthorized`: Invalid credentials
- `423 Locked`: Account temporarily locked due to failed attempts

**Success Response (200)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "dGhpcyBpcyBhIHJlZnJlc2ggdG9rZW4=",
  "token_type": "bearer",
  "user": {
    "id": "user123",
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

#### POST /api/auth/logout
**Description**: Invalidate user session and refresh token

**Headers**:
- `Authorization: Bearer <access_token>`

**Response Codes**:
- `200 OK`: Successfully logged out
- `401 Unauthorized`: Invalid or expired token

**Success Response (200)**:
```json
{
  "message": "Successfully logged out"
}
```

#### POST /api/auth/refresh
**Description**: Refresh access token using valid refresh token

**Request Body**:
```json
{
  "refresh_token": "dGhpcyBpcyBhIHJlZnJlc2ggdG9rZW4="
}
```

**Response Codes**:
- `200 OK`: Token successfully refreshed
- `400 Bad Request`: Missing refresh token
- `401 Unauthorized`: Invalid or expired refresh token

**Success Response (200)**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

#### POST /api/auth/forgot-password
**Description**: Initiate password reset process

**Request Body**:
```json
{
  "email": "user@example.com"
}
```

**Response Codes**:
- `200 OK`: Password reset initiated (regardless of email existence)
- `400 Bad Request`: Invalid email format

**Success Response (200)**:
```json
{
  "message": "Password reset instructions sent to your email"
}
```

#### POST /api/auth/reset-password
**Description**: Reset password using reset token

**Request Body**:
```json
{
  "token": "reset-token-from-email",
  "password": "NewSecurePassword123!"
}
```

**Response Codes**:
- `200 OK`: Password successfully reset
- `400 Bad Request`: Invalid input
- `401 Unauthorized`: Invalid or expired reset token

**Success Response (200)**:
```json
{
  "message": "Password has been reset successfully"
}
```

#### GET /api/auth/me
**Description**: Retrieve current user profile information

**Headers**:
- `Authorization: Bearer <access_token>`

**Response Codes**:
- `200 OK`: User profile retrieved
- `401 Unauthorized`: Invalid or expired token

**Success Response (200)**:
```json
{
  "id": "user123",
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-02T10:00:00Z"
}
```

#### PUT /api/auth/me
**Description**: Update current user profile information

**Headers**:
- `Authorization: Bearer <access_token>`

**Request Body**:
```json
{
  "name": "John Smith",
  "email": "johnsmith@example.com"
}
```

**Response Codes**:
- `200 OK`: Profile successfully updated
- `400 Bad Request`: Invalid input data
- `401 Unauthorized`: Invalid or expired token
- `409 Conflict`: Email already exists

**Success Response (200)**:
```json
{
  "id": "user123",
  "email": "johnsmith@example.com",
  "name": "John Smith",
  "updated_at": "2023-01-02T10:00:00Z"
}
```

#### DELETE /api/auth/me
**Description**: Delete current user account

**Headers**:
- `Authorization: Bearer <access_token>`

**Request Body**:
```json
{
  "password": "CurrentPassword123!"
}
```

**Response Codes**:
- `200 OK`: Account successfully deleted
- `400 Bad Request`: Missing password verification
- `401 Unauthorized`: Invalid or expired token
- `403 Forbidden`: Incorrect password verification

**Success Response (200)**:
```json
{
  "message": "Account has been deleted successfully"
}
```

## 6. Security Requirements

### 6.1 Password Security
- Passwords must be hashed using bcrypt with cost factor of 12
- Password strength validation: minimum 8 characters, with uppercase, lowercase, number, and special character
- Passwords must not be logged or stored in plain text

### 6.2 Token Security
- Access tokens expire after 15 minutes
- Refresh tokens expire after 7 days
- Refresh tokens must be stored securely and rotated on use
- Tokens must be transmitted over HTTPS only

### 6.3 Rate Limiting
- Limit login attempts to 5 per 15 minutes per IP
- Limit registration attempts to 3 per hour per IP
- Implement exponential backoff for repeated failures

### 6.4 Input Sanitization
- All user inputs must be sanitized to prevent injection attacks
- Email validation must follow RFC standards
- Special characters must be properly escaped

### 6.5 Account Security
- Lock accounts after 5 failed login attempts for 30 minutes
- Log all authentication events for security monitoring
- Implement CSRF protection where applicable

## 7. Error Handling

### 7.1 Standard Error Format
All error responses must follow this format:
```json
{
  "detail": "Descriptive error message"
}
```

### 7.2 Specific Error Messages
- Authentication errors: Generic messages to prevent enumeration attacks
- Validation errors: Specific messages to guide user correction
- Server errors: Generic 500 responses with internal logging

## 8. Data Model Requirements

### 8.1 User Model
```python
class User(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str = Field(unique=True, index=True)
    name: str
    password_hash: str
    is_active: bool = True
    is_verified: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

### 8.2 Password Reset Token Model
```python
class PasswordResetToken(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id")
    token: str = Field(unique=True)
    expires_at: datetime
    used: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

## 9. Acceptance Criteria

### 9.1 Registration Flow
- [ ] Users can register with valid email and password
- [ ] Duplicate emails are rejected
- [ ] Passwords are properly validated and hashed
- [ ] JWT tokens are returned upon successful registration
- [ ] Verification email is sent after registration

### 9.2 Login Flow
- [ ] Users can login with valid credentials
- [ ] JWT tokens are returned upon successful login
- [ ] Invalid credentials return 401 error
- [ ] Failed attempts are tracked and account locks after threshold

### 9.3 Token Management
- [ ] Access tokens expire after 15 minutes
- [ ] Refresh tokens allow extending access token validity
- [ ] Tokens are invalidated on logout
- [ ] Expired tokens return 401 error

### 9.4 Profile Management
- [ ] Authenticated users can view their profile
- [ ] Authenticated users can update their profile
- [ ] Users can delete their account with verification
- [ ] Unauthorized access to profile endpoints returns 401

### 9.5 Password Reset
- [ ] Users can initiate password reset via email
- [ ] Reset tokens are securely generated and have limited lifetime
- [ ] Users can reset password using valid token
- [ ] Used or expired tokens are rejected

### 9.6 Security Measures
- [ ] Rate limiting is enforced on authentication endpoints
- [ ] Passwords are never stored in plain text
- [ ] Input validation prevents injection attacks
- [ ] Proper error messages don't leak sensitive information