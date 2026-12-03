import requests

def test_missing_user(api_url):
    response = requests.get(f"{api_url}/users/100", timeout=5)
    assert response.status_code == 404