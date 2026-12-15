Day 23: API Testing with pytest, Validation and Error Handling

Today's goal: Move from simply sending API requests to testing API behaviour across valid inputs, invalid inputs, response data, and error conditions.

1. Review: API request and response

Today, we'll test more than the status code. We'll check the response structure, field values, data types, and behaviour when something goes wrong.

2. Validate response data
A status code of 200 does not guarantee that the response contains the correct data.

For example, suppose you expect:

{

  "id": 1,

  "name": "Leanne Graham",

  "email": "Sincere@april.biz"

}


But the API returns a different user name. The request succeeded, but the test should fail.

Overall:


# Day 23: API Testing with Validation and Error Handling

## 1. Learning goals

- Validate API response status codes and JSON data.
- Check response fields, data types, and nested JSON values.
- Send query parameters with a GET request.
- Set request timeouts.
- Understand common `requests` exceptions.
- Use `raise_for_status()` for unsuccessful HTTP responses.
- Use `pytest.mark.parametrize` to test multiple API records.
- Use `pytest.raises()` to check expected exceptions.

## 2. Project structure

```text
Patient_API_Framework/
├── conftest.py
├── pytest.ini
└── tests/
    ├── test_api_errors.py
    ├── test_get_multiple_user.py
    ├── test_get_user.py
    ├── test_missing_user.py
    └── test_query_parameters.py
```

### Shared API URL fixture (`../API_Full_Prashanth/conftest.py`)

```python
import pytest

@pytest.fixture
def api_url():
    return "https://jsonplaceholder.typicode.com"
```

Tests request `api_url` as a function argument. Pytest supplies the fixture.

## 3. Concepts learned

### A. Validate an API response

```python
response = requests.get(f"{api_url}/users/5", timeout=5)
assert response.status_code == 200

data = response.json()
assert data["id"] == 5
assert isinstance(data["name"], str)
```

- `status_code` gives the HTTP status code.
- `.json()` parses a JSON response into Python data.
- Assertions check that the response matches the expected result.

### B. Validate required and nested fields

```python
required_fields = [
    "id", "name", "username", "email",
    "address", "phone", "website", "company"
]

for field in required_fields:
    assert field in data

assert "city" in data["address"]
assert "name" in data["company"]
```

Check nested fields after the loop. They do not need to run once for every required field.

### C. Query parameters

Use the `params` argument rather than building the query string by hand:

```python
params = {"userId": 1}
response = requests.get(
    f"{api_url}/posts",
    params=params,
    timeout=5
)

assert response.status_code == 200

for post in response.json():
    assert post["userId"] == 1
```

This checks that the API returns posts for the requested user.

### D. Request timeouts

A timeout limits how long the client waits for a response:

```python
response = requests.get(
    f"{api_url}/users/1",
    timeout=5
)
```

A timeout helps prevent a test from waiting without a limit.

### E. `raise_for_status()`

`raise_for_status()` raises `requests.exceptions.HTTPError` for HTTP error responses (4xx or 5xx).

```python
response = requests.get(
    f"{api_url}/users/1000",
    timeout=5
)

with pytest.raises(requests.exceptions.HTTPError):
    response.raise_for_status()
```

A 404 response alone does not raise an exception. The call to `raise_for_status()` raises it.

### F. Common Requests exceptions

| Exception | Meaning |
|---|---|
| `requests.exceptions.Timeout` | The request took too long. |
| `requests.exceptions.ConnectionError` | The client could not connect. |
| `requests.exceptions.HTTPError` | `raise_for_status()` found an HTTP error response. |
| `requests.exceptions.RequestException` | Base class for Requests-related exceptions. |

### G. Test expected exceptions with `pytest.raises()`

```python
with pytest.raises(requests.exceptions.HTTPError):
    response.raise_for_status()
```

Use `pytest.raises()` when the test expects an exception. Printing an error message does not prove that the expected exception occurred.

## 4. Test cases

| Test file | What it checks | Tests |
|---|---|---:|
| `test_api_errors.py` | Successful request, HTTP error, and timeout | 3 |
| `test_get_multiple_user.py` | Five user IDs with parameterization | 5 |
| `test_get_user.py` | User details, required fields, data types and nested fields | 1 |
| `test_missing_user.py` | API returns 404 for a missing user | 1 |
| `test_query_parameters.py` | Posts match the `userId` query parameter | 1 |
| **Total** | | **11** |

## 5. Commands used

Run commands from the project root, with the virtual environment active.

### Install Requests

```powershell
python -m pip install requests
```

### Run all tests

```powershell
python -m pytest tests -v -p no:cacheprovider
```

- `python -m pytest` runs pytest using the active Python interpreter.
- `tests` tells pytest which folder to run.
- `-v` shows each test name and result.
- `-p no:cacheprovider` disables pytest's cache plugin.

### Run one test file

```powershell
python -m pytest tests/test_get_user.py -v -p no:cacheprovider
```

### Run tests with coverage

The environment has the `pytest-cov` plugin installed:

```powershell
python -m pytest tests --cov --cov-report=term-missing
```

Coverage shows which code was executed. It does not prove that tests are correct or complete.

## 6. Mistakes and corrections

### Mistake 1: Catching exceptions and only printing them

**Problem:** A test used `try/except` to print timeout, connection, or HTTP errors. If an exception was caught, the test could finish without an assertion and pytest could report it as passed.

**Correction:** Use `pytest.raises()` when the purpose of the test is to confirm that an exception is raised. Put reusable error handling in application code and test that behaviour separately.

### Mistake 2: Treating a 404 response as an automatic exception

**Problem:** A 404 status does not automatically raise `HTTPError` in Requests.

**Correction:** Check `response.status_code`, or call `response.raise_for_status()` when you want Requests to raise an exception for an error status.

### Mistake 3: Returning a value from a pytest test

**Learning:** Pytest uses assertions and exceptions to determine whether a test passes. A value returned by a test function is not used as the test result.

### Mistake 4: Repeating nested checks inside a loop

**Problem:** Checks such as `assert "city" in data["address"]` were placed inside the loop over required fields.

**Correction:** Keep the loop for top-level fields. Check nested fields once after the loop.

### Mistake 5: Missing timeouts on requests

**Learning:** Add a reasonable timeout to network requests so a slow or unresponsive service does not leave the test waiting indefinitely.

## 7. Final test result

Command:

```powershell
python -m pytest tests -v -p no:cacheprovider
```

Result from the completed run:

```text
platform win32 -- Python 3.13.0, pytest-9.2.0
plugins: cov-7.1.0
collected 11 items

11 passed in 7.08s
```

- Passed: 11
- Failed: 0
- Duration: 7.08 seconds
- Python: 3.13.0
- Pytest: 9.2.0

## 8. Key learnings

1. An API test should verify both the response and the expected behaviour.
2. Status codes, JSON fields, data types and nested values are useful checks.
3. Query parameters let a test request a filtered set of records.
4. A timeout gives a network request a time limit.
5. `raise_for_status()` turns an HTTP 4xx/5xx response into an `HTTPError`.
6. `pytest.raises()` checks that the expected exception occurs.
7. Parameterization lets one test cover several input values.
8. A green test run is useful evidence, but test quality still depends on meaningful assertions and good coverage.

## 9. Day 23 completion checklist

- [x] Understand API response validation.
- [x] Check JSON fields and data types.
- [x] Check nested JSON fields.
- [x] Use query parameters.
- [x] Set request timeouts.
- [x] Learn common Requests exceptions.
- [x] Use `raise_for_status()`.
- [x] Use `pytest.raises()` for expected exceptions.
- [x] Run the complete test suite.
- [x] Confirm all 11 tests pass.

**Status: Day 23 complete.**
