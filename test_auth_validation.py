import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
from backend.src.api.auth import validate_password_strength

client = TestClient(app)

def test_password_validation_with_special_character():
    """Test that password without special character returns 422, not 500"""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "test@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "password": "StrongPass1"  # Missing special character
        }
    )
    # Should return 422, not 500
    assert response.status_code == 422, f"Expected 422, got {response.status_code}: {response.text}"


def test_password_validation_with_special_character_valid():
    """Test that password with special character works (though will likely return 409 due to DB constraints)"""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "test2@example.com",
            "first_name": "Jane",
            "last_name": "Doe",
            "password": "StrongPass1!"  # With special character
        }
    )
    # Should not return 500 for validation, might return 409 due to DB constraints
    assert response.status_code != 500, f"Got 500 error: {response.text}"


def test_email_validation():
    """Test that invalid email format returns 422"""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "invalid-email",  # Invalid email format
            "first_name": "John",
            "last_name": "Doe",
            "password": "StrongPass1!"
        }
    )
    # Should return 422, not 500
    assert response.status_code == 422, f"Expected 422 for invalid email, got {response.status_code}: {response.text}"


if __name__ == "__main__":
    pytest.main([__file__])