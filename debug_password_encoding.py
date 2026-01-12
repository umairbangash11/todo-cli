import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

def debug_password_encoding():
    """Debug how different passwords are encoded in bytes"""
    
    # Test passwords
    passwords = [
        "StrongPass1!",
        "A" * 10,
        "A" * 72,
        "A" * 73,
        "MySecurePassword123!"
    ]
    
    for pwd in passwords:
        byte_len = len(pwd.encode('utf-8'))
        char_len = len(pwd)
        print(f"Password: '{pwd[:20]}{'...' if len(pwd) > 20 else ''}' | Characters: {char_len} | Bytes: {byte_len}")

if __name__ == "__main__":
    debug_password_encoding()