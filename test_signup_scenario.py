import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from utils.auth import validate_password_strength, get_password_hash
from api.auth import UserCreate
from pydantic import ValidationError

def test_signup_scenario():
    """Test the signup scenario with various password lengths"""
    print("Testing signup scenario with various password lengths...")
    
    # Test 1: Normal password should work
    try:
        user_data = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "password": "StrongPass1!"
        }
        user = UserCreate(**user_data)
        print("✓ Normal password accepted in signup model")
    except ValidationError as e:
        print(f"✗ Normal password failed validation: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error with normal password: {e}")
        return False
    
    # Test 2: Very long password should be rejected by validation
    try:
        long_password = "A" * 100  # Way too long
        user_data_long = {
            "email": "test2@example.com",
            "first_name": "Jane",
            "last_name": "Doe",
            "password": long_password
        }
        user_long = UserCreate(**user_data_long)
        print("✗ Very long password was incorrectly accepted")
        return False
    except ValidationError as e:
        print("✓ Very long password correctly rejected by validation")
    except Exception as e:
        print(f"✗ Unexpected error with long password: {e}")
        return False
    
    # Test 3: Test validation function directly
    is_valid, msg = validate_password_strength("Short1!")
    print(f"Short password validation: {is_valid}, message: {msg}")
    
    is_valid, msg = validate_password_strength("A" * 80)
    print(f"Long password validation: {is_valid}, message: {msg}")
    
    if not is_valid and "72 bytes" in msg:
        print("✓ Long password correctly rejected with proper message")
    else:
        print("✗ Long password not rejected properly")
        return False
    
    # Test 4: Test password hashing with edge cases
    try:
        # Test a password that is exactly at the boundary (should work if under 72 bytes)
        valid_password = "ValidPass1!" + "X" * 60  # Should be under 72 bytes
        hash_result = get_password_hash(valid_password)
        print("✓ Valid boundary password hashed successfully")
    except Exception as e:
        print(f"✗ Valid boundary password failed to hash: {e}")
        return False
    
    print("✓ All signup scenario tests passed")
    return True

if __name__ == "__main__":
    print("Running signup scenario tests for bcrypt fix...\n")
    
    success = test_signup_scenario()
    
    if success:
        print("\n✓ Signup scenario test passed! The bcrypt 72-byte limit fix works correctly.")
        print("  - Normal passwords are accepted")
        print("  - Overly long passwords are rejected with proper validation errors")
        print("  - Password hashing works without 500 errors")
    else:
        print("\n✗ Signup scenario test failed!")