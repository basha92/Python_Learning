#this program uses bearer token to create a new user

import requests

url = "https://gorest.co.in/public/v3/users"
#token = "gorest_yv10xIuYAvWrgc0E9jdBw2iOk9HsjawNBwec0jyLklI1i6q67"
header={"Authorization": "Bearer gorest_yv10xIuYAvWrgc0E9jdBw2iOk9HsjawNBwec0jyLklI1i6q67"}
payload = {"name":"Aarav Sharma","email":"aarav.sharma@example.com"}

response_post = requests.post(url, headers= header, json=payload, timeout=10)

data = response_post.json()

print("====Added User Details====")
print(data)