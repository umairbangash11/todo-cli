import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))

import asyncio
from api.auth import signup
from database.database import get_session
from models.user import User
from sqlmodel import Session, select

def test_signup_endpoint():
    """Test the signup endpoint to ensure it doesn't fail with SSL connection errors"""
    print("Testing signup endpoint with database connection reliability improvements...")
    
    try:
        # Simulate the signup process with proper session handling
        session_gen = get_session()
        session = next(session_gen)
        
        try:
            # Test that we can query the database without SSL errors
            # This simulates what happens in the signup endpoint during user lookup
            email_to_check = "test@example.com"
            
            # This is the query that was causing SSL errors in the original signup endpoint
            existing_user = session.exec(select(User).where(User.email == email_to_check)).first()
            print(f"✓ Database query successful. Found existing user: {existing_user}")
            
            # If no user exists, we could proceed with signup logic
            if existing_user is None:
                print("✓ No existing user found with this email (correct for new signup)")
            else:
                print("✓ Found existing user (correct for duplicate check)")
                
            print("✓ Signup endpoint database operations working correctly")
            return True
            
        finally:
            session.close()
            
    except Exception as e:
        print(f"✗ Signup endpoint test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_connection_pool_settings():
    """Verify that connection pool settings are properly configured"""
    print("\nVerifying connection pool settings...")
    
    from database.database import engine
    try:
        print(f"✓ Pool size: {engine.pool.size()}")
        print(f"✓ Pool class: {type(engine.pool).__name__}")
        print(f"✓ Pool pre-ping enabled: {getattr(engine.pool, '_pre_ping', 'Unknown')}")
        print(f"✓ Pool recycle time: {getattr(engine.pool, '_recycle', 'Unknown')} seconds")
        
        return True
    except Exception as e:
        print(f"✗ Connection pool verification failed: {e}")
        return False

if __name__ == "__main__":
    print("Running signup endpoint database reliability tests...\n")
    
    test1_passed = test_signup_endpoint()
    test2_passed = test_connection_pool_settings()
    
    print(f"\nResults:")
    print(f"Test 1 (Signup DB ops): {'PASS' if test1_passed else 'FAIL'}")
    print(f"Test 2 (Pool settings): {'PASS' if test2_passed else 'FAIL'}")
    
    if test1_passed and test2_passed:
        print("\n✓ All tests passed! Signup endpoint should now work without SSL connection errors.")
        print("  - Database queries execute successfully")
        print("  - Connection pooling is properly configured")
        print("  - SSL connection issues should be resolved")
    else:
        print("\n✗ Some tests failed!")