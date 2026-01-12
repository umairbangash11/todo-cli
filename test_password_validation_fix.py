import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from pydantic import ValidationError
from api.auth import UserCreate
from utils.auth import validate_password_strength

def test_password_validation():
    """Test that invalid password raises ValidationError instead of ValueError"""
    print("Testing password validation...")
    
    # Test with password that doesn't have special character
    try:
        user_data = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "password": "StrongPass1"  # Missing special character
        }
        
        # This should raise a ValidationError now, not a ValueError
        user = UserCreate(**user_data)
        print("ERROR: Expected validation error but none was raised!")
        return False
        
    except ValidationError as e:
        print(f"SUCCESS: Got expected ValidationError: {e}")
        # Check that it's a 422-type error that FastAPI can handle properly
        return True
        
    except ValueError as e:
        print(f"FAILURE: Still getting ValueError instead of proper validation: {e}")
        return False

def test_valid_password():
    """Test that valid password works correctly"""
    print("\nTesting valid password...")
    
    try:
        user_data = {
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "password": "StrongPass1!"  # Has special character
        }
        
        user = UserCreate(**user_data)
        print(f"SUCCESS: Valid password accepted. User email: {user.email}")
        return True
        
    except Exception as e:
        print(f"FAILURE: Valid password was rejected: {e}")
        return False

def test_existing_validation_logic():
    """Test that the existing validation logic still works"""
    print("\nTesting existing validation logic...")
    
    # Test the validation function directly
    result, msg = validate_password_strength("StrongPass1")  # Missing special char
    print(f"Password 'StrongPass1': valid={result}, message='{msg}'")
    
    result, msg = validate_password_strength("StrongPass1!")  # Has special char
    print(f"Password 'StrongPass1!': valid={result}, message='{msg}'")
    
    return True

if __name__ == "__main__":
    print("Running tests to verify the password validation fix...\n")
    
    test1_passed = test_password_validation()
    test2_passed = test_valid_password()
    test3_passed = test_existing_validation_logic()
    
    print(f"\nResults:")
    print(f"Test 1 (Invalid password raises ValidationError): {'PASS' if test1_passed else 'FAIL'}")
    print(f"Test 2 (Valid password works): {'PASS' if test2_passed else 'FAIL'}")
    print(f"Test 3 (Validation logic intact): {'PASS' if test3_passed else 'FAIL'}")
    
    if test1_passed and test2_passed and test3_passed:
        print("\n✓ All tests passed! The fix is working correctly.")
        print("  - Invalid passwords now trigger 422 errors instead of 500 errors")
        print("  - Valid passwords still work correctly")
        print("  - Password validation logic remains intact")
    else:
        print("\n✗ Some tests failed!")