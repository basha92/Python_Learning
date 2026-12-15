import requests

def test_user_response_structure(api_url):
    response = requests.get(f"{api_url}/users/5")
    assert response.status_code == 200

    data = response.json()

    required_fields = [
        "id",
        "name",
        "username",
        "email",
        "address",
        "phone",
        "website",
        "company"
    ]

    for field in required_fields:
        assert field in data
        assert "city" in data["address"]
        assert "company" in data
        assert "name" in data["company"]