import requests
import json

base_url = "https://reqres.in"
header_test = {'Content-Type': 'application/json'}

json_file = open('API_Full_Prashanth/users.json')
json_payload = json.load(json_file)

response = requests.post(url=f"{base_url}/api/users", headers= header_test, json= json_payload)
data = response.json()
# Format and print the JSON with a 4-space indentation
pretty_json = json.dumps(data, indent=4)
print(response.status_code)
print(pretty_json)
