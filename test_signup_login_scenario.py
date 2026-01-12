import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from utils.auth import get_password_hash, verify_password

def test_signup_login_scenario():
    """Test the signup and login scenario with password truncation"""
    print("Testing signup/login scenario with password truncation...")
    
    # Simulate signup process
    print("\n--- SIGNUP PROCESS ---")
    
    # Test with normal password
    normal_user_password = "StrongPass1!"
    print(f"User provides password during signup: '{normal_user_password}' (length: {len(normal_user_password)})")
    
    # During signup, password gets hashed
    stored_hash = get_password_hash(normal_user_password)
    print(f"Password stored in DB (truncated if needed): {stored_hash[:30]}...")
    
    # Verify the stored hash works
    is_correct = verify_password(normal_user_password, stored_hash)
    print(f"Signup verification successful: {is_correct}")
    
    if not is_correct:
        print("❌ FAILED: Normal password signup failed")
        return False
    
    # Test with very long password
    long_user_password = "VeryLongPasswordThatExceedsTheBcrypt72ByteLimitByFar!" + "X" * 50
    print(f"\nUser provides LONG password during signup: '{long_user_password[:30]}...' (length: {len(long_user_password)})")
    
    # During signup, long password gets hashed (with truncation)
    stored_long_hash = get_password_hash(long_user_password)
    print(f"Password stored in DB (truncated if needed): {stored_long_hash[:30]}...")
    
    # Verify the stored hash works with the original long password
    is_long_correct = verify_password(long_user_password, stored_long_hash)
    print(f"Signup verification successful: {is_long_correct}")
    
    if not is_long_correct:
        print("❌ FAILED: Long password signup failed")
        return False
    
    print("\n--- LOGIN PROCESS ---")
    
    # Simulate login process with normal password
    login_password_normal = "StrongPass1!"
    is_valid_login_normal = verify_password(login_password_normal, stored_hash)
    print(f"Login with normal password: {is_valid_login_normal}")
    
    if not is_valid_login_normal:
        print("❌ FAILED: Normal password login failed")
        return False
    
    # Simulate login process with long password
    login_password_long = "VeryLongPasswordThatExceedsTheBcrypt72ByteLimitByFar!" + "X" * 50
    is_valid_login_long = verify_password(login_password_long, stored_long_hash)
    print(f"Login with long password: {is_valid_login_long}")
    
    if not is_valid_login_long:
        print("❌ FAILED: Long password login failed")
        return False
    
    # Test that wrong password doesn't work
    wrong_password = "WrongPassword123!"
    is_valid_wrong = verify_password(wrong_password, stored_hash)
    print(f"Login with WRONG password (should be False): {is_valid_wrong}")
    
    if is_valid_wrong:
        print("❌ FAILED: Wrong password incorrectly validated")
        return False
    
    print("\n✅ All signup/login tests passed!")
    return True

def test_edge_cases():
    """Test edge cases for the password truncation"""
    print("\n--- EDGE CASES ---")
    
    # Test with multi-byte characters
    multi_byte_password = "Passw0rd_with_unicode_🚀" * 10  # Contains 4-byte UTF-8 character
    print(f"Testing multi-byte password: {len(multi_byte_password)} chars, {len(multi_byte_password.encode('utf-8'))} bytes")
    
    # Hash it
    multi_hash = get_password_hash(multi_byte_password)
    
    # Verify it
    is_valid_multi = verify_password(multi_byte_password, multi_hash)
    print(f"Multi-byte password verification: {is_valid_multi}")
    
    if not is_valid_multi:
        print("❌ FAILED: Multi-byte character password failed")
        return False
    
    # Test with exactly 72 bytes
    exactly_72_bytes = "A" * 72
    exactly_hash = get_password_hash(exactly_72_bytes)
    is_valid_72 = verify_password(exactly_72_bytes, exactly_hash)
    print(f"Exactly 72-byte password verification: {is_valid_72}")
    
    if not is_valid_72:
        print("❌ FAILED: Exactly 72-byte password failed")
        return False
    
    # Test with 73 bytes (should be truncated)
    seventy_three_bytes = "A" * 73
    seventy_three_hash = get_password_hash(seventy_three_bytes)
    is_valid_73 = verify_password(seventy_three_bytes, seventy_three_hash)
    print(f"73-byte password verification: {is_valid_73}")
    
    if not is_valid_73:
        print("❌ FAILED: 73-byte password failed")
        return False
    
    print("✅ All edge case tests passed!")
    return True

if __name__ == "__main__":
    success1 = test_signup_login_scenario()
    success2 = test_edge_cases()
    
    if success1 and success2:
        print("\n🎉 All signup/login and edge case tests passed!")
        print("The bcrypt 72-byte limit issue has been successfully resolved!")
    else:
        print("\n❌ Some tests failed!")