import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

#printing status code - expected 200
print("Status code:", response.status_code)

#printing action body
print("Response body:", response.json())