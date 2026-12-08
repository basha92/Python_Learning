#this program uses bearer token to create a new user

import requests

url = "https://gorest.co.in/public/v3/users"
#token = "gorest_nAHjbYcIGHAtzvrJQXkft0MRG1Q8gBcvHoXu6LI4v2P1plAjR"
header={
    "Content-Type": "application/json",
    "Authorization": "Bearer gorest_nAHjbYcIGHAtzvrJQXkft0MRG1Q8gBcvHoXu6LI4v2P1plAjR"
}
payload = {
    "name": "Prasanth 123",
    "email": "testmail52369@example.com",  #update mail id each time to avoid duplication error
    "status": "active"
}

response_post = requests.post(url, headers= header, json=payload, timeout=10)

data = response_post.json()

print("====Added User Details====")
print(data)

assert response_post.status_code == 201