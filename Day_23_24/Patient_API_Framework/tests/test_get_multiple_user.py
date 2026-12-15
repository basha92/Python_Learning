import requests
import pytest


@pytest.mark.parametrize("user_id",
    [1, 2, 3, 4, 5])
def test_multiple_users(api_url, user_id):
    response = requests.get(f"{api_url}/users/{user_id}", timeout=5)
    assert response.status_code == 200

    data = response.json()

    # asserting the data is real
    assert data["id"] == user_id