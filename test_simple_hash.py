import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from utils.auth import get_password_hash

def test_simple_hash():
    """Test just the password hashing function"""
    try:
        print("Testing simple password hash...")
        result = get_password_hash("StrongPass1!")
        print(f"Hash successful: {result[:20]}...")
        return True
    except Exception as e:
        print(f"Hash failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_simple_hash()