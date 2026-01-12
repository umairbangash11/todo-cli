# Data Model: Authentication Endpoints

## User Model
```python
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str = Field(unique=True, index=True)
    first_name: str
    last_name: str
    password_hash: str
    is_active: bool = Field(default=True)
    is_verified: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime(timezone=True)))
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime(timezone=True)))
```

## Validation Rules
- Email: Must be unique and follow RFC standards
- Password: Must be at least 8 characters, with uppercase, lowercase, number, and special character
- First name, Last name: Required fields
- is_active: Defaults to True
- is_verified: Defaults to False

## State Transitions
- User account created with is_active=True and is_verified=False (after email verification, set to True)
- User account can be deactivated by setting is_active=False

## Password Reset Token Model
```python
class PasswordResetToken(SQLModel, table=True):
    __tablename__ = "password_reset_tokens"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id")
    token: str = Field(unique=True)
    expires_at: datetime
    used: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
```