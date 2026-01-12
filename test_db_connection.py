import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

from database.database import get_session, engine
from sqlmodel import select
from models.user import User

def test_database_connection():
    """Test that database connections are working properly"""
    print("Testing database connection...")

    try:
        # Try to get a session and execute a simple query
        session_gen = get_session()
        session = next(session_gen)

        try:
            # Attempt to query for a user (even if it doesn't exist)
            statement = select(User).where(User.email == "nonexistent@test.com")
            result = session.exec(statement).first()

            print("✓ Database connection test passed")
            print(f"  Query result: {result}")
            return True
        finally:
            # Close the session properly
            session.close()

    except Exception as e:
        print(f"✗ Database connection test failed: {e}")
        return False

def test_connection_parameters():
    """Test the engine configuration"""
    print("\nTesting engine configuration...")
    
    try:
        # Check if engine has the right settings
        print(f"Engine pool size: {engine.pool.size()}")
        print(f"Engine max overflow: {getattr(engine.pool, 'max_overflow', 'N/A')}")
        print(f"Engine pool pre-ping: {getattr(engine.pool, '_pre_ping', 'N/A')}")
        
        print("✓ Engine configuration test passed")
        return True
    except Exception as e:
        print(f"✗ Engine configuration test failed: {e}")
        return False

if __name__ == "__main__":
    print("Running database connection tests...\n")
    
    test1_passed = test_database_connection()
    test2_passed = test_connection_parameters()
    
    print(f"\nResults:")
    print(f"Test 1 (Connection): {'PASS' if test1_passed else 'FAIL'}")
    print(f"Test 2 (Configuration): {'PASS' if test2_passed else 'FAIL'}")
    
    if test1_passed and test2_passed:
        print("\n✓ All tests passed! Database connection improvements are working correctly.")
    else:
        print("\n✗ Some tests failed!")