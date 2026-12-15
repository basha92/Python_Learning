import requests

def test_query_parameters(api_url):

    #url = "https://jsonplaceholder.typicode.com/posts"

    params = {
        "userId": 1
    }

    response = requests.get(f"{api_url}/posts", params=params, timeout=5)

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0

    for post in data:
        assert post["userId"] == 1