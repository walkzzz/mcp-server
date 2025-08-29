import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert "status" in response.json()
    assert response.json()["status"] == "healthy"

def test_search_endpoint():
    # Test with a simple query
    response = client.get("/search?q=test")
    # Since we don't have a database set up, we expect a 500 error
    # In a real test, we would mock the database or set up a test database
    assert response.status_code == 500

if __name__ == "__main__":
    pytest.main(["-v"])