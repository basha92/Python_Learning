import requests
import pytest

@pytest.mark.negative
def test_user_not_found(api_url):
    #use get method to find the user
    response = requests.get(f"{api_url}/users/9999")

    assert response.status_code == 404