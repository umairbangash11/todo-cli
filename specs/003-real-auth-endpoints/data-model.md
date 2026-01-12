# Data Model: Password Handling for Bcrypt 72-Byte Limit

## Password Handling Functions

### get_password_hash(password: str) -> str
- **Purpose**: Generate a bcrypt hash for the given password
- **Change**: Truncate password to first 72 bytes (UTF-8) before hashing if needed
- **Encoding**: Use `password.encode('utf-8')[:72].decode('utf-8', errors='ignore')`
- **Return**: Hashed password string using bcrypt algorithm

### verify_password(plain_password: str, hashed_password: str) -> bool
- **Purpose**: Verify a plain password against a hashed password
- **Change**: Truncate plain password to first 72 bytes (UTF-8) before verification if needed
- **Encoding**: Use same truncation as in `get_password_hash`
- **Return**: Boolean indicating if password matches the hash

### validate_password_strength(password: str) -> tuple[bool, str]
- **Purpose**: Validate password strength according to requirements
- **Change**: Add check for 72-byte limit as first validation
- **Logic**: Check `len(password.encode('utf-8')) > 72` before other validations
- **Return**: Tuple of (is_valid, error_message)

## Validation Rules
- Password must not exceed 72 bytes when UTF-8 encoded
- Password must be at least 8 characters long
- Password must contain uppercase, lowercase, digit, and special character
- Error message: "Password must not exceed 72 bytes when encoded"