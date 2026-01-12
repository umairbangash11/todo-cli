def safe_get_password_hash(password: str) -> str:
    """Generate a hash for the given password with extra safety checks.
    
    Note: bcrypt has a 72-byte limit. For passwords longer than 72 bytes,
    we truncate to 72 bytes to prevent ValueError during hashing.
    """
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    
    # Validate input
    if not isinstance(password, str):
        raise TypeError("Password must be a string")
    
    # Check if password exceeds bcrypt's 72-byte limit
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        # Truncate to 72 bytes and decode back to string
        truncated_password = password_bytes[:72].decode('utf-8', errors='ignore')
        print(f"Truncating password from {len(password_bytes)} to {len(truncated_password.encode('utf-8'))} bytes")
        return pwd_context.hash(truncated_password)
    
    print(f"Password length: {len(password_bytes)} bytes (under limit)")
    return pwd_context.hash(password)

def test_safe_hash():
    """Test the safe password hashing function"""
    try:
        print("Testing safe password hash with normal password...")
        result = safe_get_password_hash("StrongPass1!")
        print(f"Hash successful: {result[:20]}...")
        
        print("\nTesting with long password...")
        long_pwd = "A" * 80
        result2 = safe_get_password_hash(long_pwd)
        print(f"Long password hash successful: {result2[:20]}...")
        
        return True
    except Exception as e:
        print(f"Safe hash failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_safe_hash()