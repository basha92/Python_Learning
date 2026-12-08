import requests
import json

url = "https://gorest.co.in/public/v3/users"
parameters = {'page':'3',
              'page[size]':'2'}

response = requests.get(url, params= parameters)
data = response.json()
# Format and print the JSON with a 4-space indentation
pretty_json = json.dumps(data, indent=4)

print(pretty_json)

assert response.status_code == 200