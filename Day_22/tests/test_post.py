import requests
import pytest

@pytest.mark.post
def test_create_user(api_url):

    payload = {
        "name": "Aaron",
        "username": "aaron123",
        "email": "aaron@example.com"
    }

    response = requests.post(f"{api_url}/users", payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Aaron"
    assert data["username"] == "aaron123"
    assert data["email"] == "aaron@example.com"
    assert "id" in data