import pytest
import json
from utils.api_client import APIClient

@pytest.fixture(scope="module")
def api_client():
    return APIClient()

def test_get_users(api_client):
    response_get = api_client.get("users")
    get_data = response_get.json()
    print(json.dumps(get_data, indent=4))
    assert response_get.status_code == 200
    assert len(response_get.json()) > 0

def test_create_users(api_client):
    #1. create data to insert or add
    user_data = {
        'name': 'Prasanth',
        'username': 'qa user',
        'email':'test@gmail.com'
    }

    #2. send through post
    response_post = api_client.post("users", user_data)
    post_data = response_post.json()
    print(json.dumps(post_data, indent=4))

    #3.ensure the data is added
    assert response_post.status_code == 201

    #vaidation
    #assert response_post.json()['name'] == 'Prasanth'
    assert post_data["name"] == "Prasanth"
    assert post_data["username"] == "qa user"
    assert post_data["email"] == "test@gmail.com"
    assert "id" in post_data

    #getting the added user to confirm - this works with the actual api but for demo:
    #JSONPlaceholder is a demo API. It returns a simulated POST response, but doesn’t save the new user. 
    # So even with the f-string, a later GET may not find that user.
    #ID = response_post.json()['id']
    #response_new = api_client.get("users/ID")
    #new_data = response_new.json()
    #print(json.dumps(new_data, indent=4))
    #assert response_new.json()['name'] == 'Prasanth'

