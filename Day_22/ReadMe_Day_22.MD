# **Day 22: API Testing with Python and pytest**

## **1. What is API testing?**

API stands for Application Programming Interface.

An API allows two software systems to communicate.

For example, imagine a medical-device application that sends patient case details to an upstream case management system.

A typical flow might look like this:

**Patient case application**

Sends patient case details

**API endpoint**

Receives the request

**Case management system**

Processes and stores the data

API testing checks whether this communication works as expected.

For example:

- Does the API return the correct patient case?
- Does it return the correct status code?
- Does it reject invalid input?
- Does it return the expected JSON response?
- Does it handle missing or incorrect data?

## **2. Understand REST APIs**

REST is a common approach for building web APIs.

Here are the HTTP methods you should know:

| Method | Purpose             | Example                |
| ------ | ------------------- | ---------------------- |
| GET    | Retrieve data       | Get patient details    |
| POST   | Create data         | Create a patient case  |
| PUT    | Replace data        | Update patient details |
| PATCH  | Update part of data | Change case status     |
| DELETE | Delete data         | Delete a test record   |


## **3. Understand HTTP status codes**

When you send an API request, the server returns a status code.

| Code | Meaning                      |
| ---- | ---------------------------- |
| 200  | Request successful           |
| 201  | Resource created             |
| 204  | Successful, no response body |
| 400  | Bad request                  |
| 401  | Authentication required      |
| 403  | Access forbidden             |
| 404  | Resource not found           |
| 500  | Internal server error        |

As a tester, you should check both the status code and the response body.

## **4. Install the Requests library**

Python's `requests` library lets you send HTTP requests.

Activate your virtual environment and run:

```
python -m pip install requests
```

Verify installation:

```
python -m pip show requests
```

## **5. Your first GET request**

We'll use JSONPlaceholder, a public demo API.

Endpoint:

`https://jsonplaceholder.typicode.com/users/1`

Create a file named `api_get_test.py`.

```
import requestsurl = "https://jsonplaceholder.typicode.com/users/1"response = requests.get(url)print("Status code:", response.status_code)print("Response body:", response.json())
```

Run:

```
python api_get_test.py
```

You should receive a successful response with user details.

### **Understand the code**

- `requests.get(url)` sends a GET request.
- `response.status_code` returns the HTTP status code.
- `response.json()` converts the JSON response into a Python object, usually a dictionary.

## **6. Convert the GET request into a pytest test**

Now let's use what you learned in Days 16–20.

Create `test_api.py`:

```
import requestsdef test_get_user():    url = "https://jsonplaceholder.typicode.com/users/1"    response = requests.get(url)    assert response.status_code == 200    data = response.json()    assert data["id"] == 1    assert data["name"] == "Leanne Graham"    assert "email" in data
```

Run:

```
python -m pytest tests -v
```

If you keep API tests separate from your existing tests, you can create:

```
Day_22/
└── API_Testing/
    ├── api_get_test.py
    └── tests/
        └── test_api.py
```

Run from the `API_Testing` folder.

Note: This exercise needs an internet connection because it calls a public demo API.

## **7. Test a POST request**

A POST request sends data to the API.

For this exercise, JSONPlaceholder accepts demo POST requests but does not permanently save them.

```
import requestsdef test_create_user():    url = "https://jsonplaceholder.typicode.com/users"    payload = {        "name": "Aaron",        "username": "aaron123",        "email": "aaron@example.com"    }    response = requests.post(url, json=payload)    assert response.status_code == 201    data = response.json()    assert data["name"] == "Aaron"    assert data["username"] == "aaron123"    assert data["email"] == "aaron@example.com"    assert "id" in data
```

### **What is&#x20;**`payload`**?**

Payload is the data you send to the API.

Here, `json=payload` tells Requests to send the dictionary as JSON.

The server returns a response. Your test checks whether the response contains the expected data.

## **8. Test negative scenarios**

A good tester does not check only successful requests.

Try retrieving a user ID that does not exist:

```
def test_user_not_found():    url = "https://jsonplaceholder.typicode.com/users/9999"    response = requests.get(url)    assert response.status_code == 404
```

This checks how the API handles a request for a missing resource.

## **9. Add a pytest fixture**

You can use fixtures to avoid repeating the API URL.

Create this in `tests/conftest.py`:

```
import pytestimport requests@pytest.fixturedef api_url():    return "https://jsonplaceholder.typicode.com"
```

Use it in your test:

```
def test_get_user(api_url):    response = requests.get(f"{api_url}/users/1")    assert response.status_code == 200    data = response.json()    assert data["id"] == 1
```

This is the same fixture injection concept you learned earlier.

## **10. Today's exercises**

Use the JSONPlaceholder demo API.

**Exercise 1: GET requests**

- Retrieve user ID 1.
- Check status code 200.
- Check the user's ID and name.
- Check that the email field exists.

**Exercise 2: POST requests**

- Create a demo user.
- Check status code 201.
- Verify the returned name and email.
- Verify that the response contains an ID.

**Exercise 3: Negative testing**

- Request user ID 9999.
- Check status code 404.
- Check the response body.

**Exercise 4: pytest fixtures**

- Create an API URL fixture in `../API_Full_Prashanth/conftest.py`.
- Use the fixture in at least two tests.
- Run the full test suite.

## **11. Mini project: Patient Case API Test Suite**

Create a small API test suite that represents a patient case workflow.

Use this structure:

```
Patient_API_Framework/
│
├── tests/
│   ├── conftest.py
│   ├── test_get_user.py
│   ├── test_create_user.py
│   └── test_negative_api.py
│
└── pytest.ini
```

Your test suite should cover:

| Scenario               | Expected result      |
| ---------------------- | -------------------- |
| Retrieve existing user | 200                  |
| Create a demo user     | 201                  |
| Retrieve missing user  | 404                  |
| Verify response fields | Expected JSON values |

Keep the tests focused on API behaviour. Do not use real patient details or confidential company data.

## **12. Video and learning resources**

These are useful references for today's lesson:

- [Requests: Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/?utm_source=chatgpt.com)
- [JSONPlaceholder API guide](https://jsonplaceholder.typicode.com/guide/?utm_source=chatgpt.com)
- [pytest documentation](https://docs.pytest.org/en/stable/?utm_source=chatgpt.com)

Spend around 1.5 hours on learning resources. Use the remaining time to write and run tests.

## **13. Knowledge check**

**Day 22 quiz**

0/4 answered

**1. Which HTTP method is used to retrieve data?**

POST

GET

DELETE



**2. What does status code 201 mean?**

Resource created

Not found

Server error



**3. What does response.json() do?**

Sends a request

Converts JSON response into Python data

Checks the status code



**4. What does a 404 response mean?**

Successful request

Authentication required

Resource not found



Check answers

## **Day 22 completion tracker**

**Progress**

**0/8**

Install requests

Complete GET request exercise

Complete POST request exercise

Complete negative API test

Create and use pytest fixture

Complete mini project

Run the full test suite

Save code and notes to GitHub

**Your first task:** Install `requests` and run the GET request. Share your output and code. I'll review it before we move to POST requests.

Remember, the aim is not just to make an API call. It is to build a test that checks the response and catches a failure.