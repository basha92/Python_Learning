#Put - this request updates the already existing data.
#POST - add the new set of data

import requests

#executing get to check the status before updating
head = {'Accept': 'text/plain'}
url = 'https://fakerestapi.azurewebsites.net/api/v1/Activities/12'
response = requests.get(url, headers= head)
data = response.json()
print("=====Before Update=====")
print(data)

#executing put to update the existing data
head = {'Accept': 'text/plain',
        'Content-Type': 'application/json'}

#sending payload to update the data
payload = {
  "id": 25,
  "title": "Test Suite",
  "dueDate": "2026-12-07T15:01:10.411Z",
  "completed": True
}
response_put = requests.put(url, headers= head, json=payload)
data_put = response_put.json()
print("=====After Update=====")
print(data_put)