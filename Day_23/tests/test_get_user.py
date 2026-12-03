import requests

def test_get_user(api_url):
    response = requests.get(f"{api_url}/users/5")
    assert response.status_code == 200

    data = response.json()

#asserting the data is real
    assert data["id"] == 5
    assert data["name"] == "Chelsey Dietrich"
    assert data["email"] == "Lucio_Hettinger@annie.ca"

    #asserting data type is as expected
    assert isinstance(data["id"], int)
    assert isinstance(data["name"], str)
    assert isinstance(data["email"], str)