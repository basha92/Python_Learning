#test_get_posts_by_user

import requests

def test_get_posts_by_user():

    url = "https://jsonplaceholder.typicode.com/posts"

    params = {
        "userId": 1
    }

    response = requests.get(url, params=params)

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0

    for post in data:
        assert post["userId"] == 1