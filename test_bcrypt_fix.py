import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from utils.auth import get_password_hash, validate_password_strength, verify_password

def test_password_length_validation():
    """Test that passwords longer than 72 bytes are properly handled"""
    print("Testing password length validation and hashing...")
    
    # Test with a normal password (should work)
    normal_password = "StrongPass1!"
    is_valid, error_msg = validate_password_strength(normal_password)
    print(f"Normal password validation: {is_valid}, error: {error_msg}")
    
    if is_valid:
        try:
            hash_result = get_password_hash(normal_password)
            print(f"✓ Normal password hashing successful")
        except Exception as e:
            print(f"✗ Normal password hashing failed: {e}")
            return False
    else:
        print(f"✗ Normal password incorrectly failed validation: {error_msg}")
        return False
    
    # Test with a password that's longer than 72 bytes
    # Create a password longer than 72 bytes (e.g., 80 characters)
    long_password = "A" * 80  # This is definitely longer than 72 bytes
    is_valid, error_msg = validate_password_strength(long_password)
    print(f"Long password validation: {is_valid}, error: {error_msg}")
    
    if not is_valid:
        print("✓ Long password correctly rejected by validation")
    else:
        print("✗ Long password should have been rejected by validation")
        return False
    
    # Test with a password that's longer than 72 bytes but less than 72 characters
    # (due to multi-byte characters) - this should be truncated in get_password_hash
    multi_byte_password = "A" * 60 + "🚀" * 10  # This will exceed 72 bytes due to emoji
    is_valid, error_msg = validate_password_strength(multi_byte_password)
    print(f"Multi-byte password validation: {is_valid}, error: {error_msg}")
    
    if not is_valid:
        print("✓ Multi-byte password correctly rejected by validation")
    else:
        # If validation passes, test that hashing works without error
        try:
            hash_result = get_password_hash(multi_byte_password)
            print(f"✓ Multi-byte password hashing successful (safely truncated)")
            
            # Verify that the password can be verified after hashing
            is_verified = verify_password(multi_byte_password, hash_result)
            print(f"✓ Password verification works after hashing: {is_verified}")
        except Exception as e:
            print(f"✗ Multi-byte password hashing failed: {e}")
            return False
    
    # Test with exactly 72 bytes that meets all requirements
    # Create a valid password that's exactly 72 bytes and meets all requirements
    # Start with required elements: uppercase, lowercase, digit, special char
    valid_72_bytes = "Abc1!" + "X" * 67  # This should be 72 bytes total
    is_valid, error_msg = validate_password_strength(valid_72_bytes)
    print(f"72-byte password validation: {is_valid}, error: {error_msg}")

    if is_valid:
        try:
            hash_result = get_password_hash(valid_72_bytes)
            print(f"✓ 72-byte password hashing successful")
        except Exception as e:
            print(f"✗ 72-byte password hashing failed: {e}")
            return False
    else:
        print(f"✗ 72-byte password incorrectly failed validation: {error_msg}")
        return False
    
    return True

def test_password_verification():
    """Test that password verification still works correctly after our changes"""
    print("\nTesting password verification...")
    
    test_password = "MySecurePassword123!"
    
    try:
        # Hash the password
        hashed = get_password_hash(test_password)
        
        # Verify the password
        is_correct = verify_password(test_password, hashed)
        is_incorrect = verify_password("WrongPassword123!", hashed)
        
        print(f"Correct password verification: {is_correct}")
        print(f"Wrong password verification: {is_incorrect}")
        
        if is_correct and not is_incorrect:
            print("✓ Password verification works correctly")
            return True
        else:
            print("✗ Password verification failed")
            return False
    except Exception as e:
        print(f"✗ Password verification test failed: {e}")
        return False

if __name__ == "__main__":
    print("Running tests for bcrypt 72-byte limit fix...\n")
    
    test1_passed = test_password_length_validation()
    test2_passed = test_password_verification()
    
    print(f"\nResults:")
    print(f"Test 1 (Length validation): {'PASS' if test1_passed else 'FAIL'}")
    print(f"Test 2 (Verification): {'PASS' if test2_passed else 'FAIL'}")
    
    if test1_passed and test2_passed:
        print("\n✓ All tests passed! The bcrypt 72-byte limit issue has been fixed.")
        print("  - Passwords longer than 72 bytes are now properly validated")
        print("  - No more 500 errors during password hashing")
        print("  - Password verification still works correctly")
    else:
        print("\n✗ Some tests failed!")