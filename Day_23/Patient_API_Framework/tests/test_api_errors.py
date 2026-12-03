import pytest
import requests


def test_api_request_success(api_url):
    response = requests.get(
        f"{api_url}/users/1",
        timeout=5
    )

    response.raise_for_status()

    assert response.status_code == 200


def test_api_http_error(api_url):
    response = requests.get(
        f"{api_url}/users/1000",
        timeout=5
    )

    with pytest.raises(requests.exceptions.HTTPError):
        response.raise_for_status()


def test_api_timeout():
    with pytest.raises(requests.exceptions.Timeout):
        requests.get(
            "https://jsonplaceholder.typicode.com/users/1",
            timeout=0.000001
        )