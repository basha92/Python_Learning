import requests
import pytest

@pytest.mark.get
def test_get_user(api_url):
    response = requests.get(f"{api_url}/users/1")
    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
    assert "email" in data