import pytest
import requests

def test_timeout_handling(api_url):
    with pytest.raises(requests.exceptions.Timeout):
        response = requests.get(f"{api_url}/users/1", timeout=5)
        return response