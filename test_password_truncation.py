import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from utils.auth import get_password_hash, verify_password, validate_password_strength

def test_password_truncation():
    """Test that password truncation works correctly for both hashing and verification"""
    print("Testing password truncation implementation...")
    
    # Test 1: Normal password should work as before
    normal_password = "StrongPass1!"
    print(f"\n1. Testing normal password: '{normal_password}'")
    
    # Hash the password
    hashed = get_password_hash(normal_password)
    print(f"   Password hashed successfully: {hashed[:30]}...")
    
    # Verify the password
    is_valid = verify_password(normal_password, hashed)
    print(f"   Password verification: {is_valid}")
    
    if not is_valid:
        print("   ❌ FAILED: Normal password verification failed")
        return False
    else:
        print("   ✅ PASSED: Normal password works correctly")
    
    # Test 2: Very long password should be truncated and still work
    very_long_password = "A" * 100  # Way over the 72-byte limit
    print(f"\n2. Testing very long password: {len(very_long_password)} characters")
    
    # Hash the long password
    hashed_long = get_password_hash(very_long_password)
    print(f"   Long password hashed successfully: {hashed_long[:30]}...")
    
    # Verify with the same long password
    is_valid_long = verify_password(very_long_password, hashed_long)
    print(f"   Long password verification: {is_valid_long}")
    
    if not is_valid_long:
        print("   ❌ FAILED: Long password verification failed")
        return False
    else:
        print("   ✅ PASSED: Long password works correctly with truncation")
    
    # Test 3: Long password should also verify with its first 72 bytes
    first_72_bytes = very_long_password[:72]
    is_valid_with_truncated = verify_password(first_72_bytes, hashed_long)
    print(f"\n3. Testing if truncated version verifies with full hash: {is_valid_with_truncated}")
    
    if is_valid_with_truncated:
        print("   ✅ PASSED: Truncation logic is consistent")
    else:
        print("   ❌ FAILED: Truncation logic is inconsistent")
        return False
    
    # Test 4: Different long passwords (first 72 bytes different) should not verify against each other
    different_long_password = "B" * 100  # Different character, also over 72 bytes
    hashed_different = get_password_hash(different_long_password)
    is_valid_cross_check = verify_password(very_long_password, hashed_different)
    print(f"\n4. Testing cross-verification (should be False): {is_valid_cross_check}")
    
    if not is_valid_cross_check:
        print("   ✅ PASSED: Different passwords correctly don't match")
    else:
        print("   ❌ FAILED: Different passwords incorrectly matched")
        return False
    
    # Test 5: Validation should reject passwords over 72 bytes
    is_validated, validation_msg = validate_password_strength("C" * 80)
    print(f"\n5. Testing validation for long password: is_valid={is_validated}, message='{validation_msg}'")
    
    if not is_validated and "72 bytes" in validation_msg:
        print("   ✅ PASSED: Validation correctly rejects long passwords")
    else:
        print("   ❌ FAILED: Validation doesn't properly reject long passwords")
        return False
    
    # Test 6: Validation should accept a password with exactly 72 bytes
    # Create a valid password that's exactly 72 bytes and meets requirements
    valid_72_bytes = "ValidPass1!" + "X" * 61  # This should be 72 bytes total
    is_validated_72, validation_msg_72 = validate_password_strength(valid_72_bytes)
    print(f"\n6. Testing validation for 72-byte password: is_valid={is_validated_72}")
    
    if is_validated_72:
        print("   ✅ PASSED: 72-byte password passes validation")
    else:
        print(f"   ❌ FAILED: 72-byte password failed validation: {validation_msg_72}")
        return False
    
    print("\n✅ All tests passed! Password truncation implementation is working correctly.")
    return True

if __name__ == "__main__":
    success = test_password_truncation()
    if success:
        print("\n🎉 Password truncation feature successfully implemented and tested!")
    else:
        print("\n❌ Some tests failed!")