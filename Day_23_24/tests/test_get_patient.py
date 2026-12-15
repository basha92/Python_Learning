import requests

def test_get_patient(api_url):

    try:
        response = requests.get(f"{api_url}/users/1", timeout=5)

        #Status Verification: response.raise_for_status() checks if the server responded with a success code
        #(like 200 OK) and triggers an error if it receives a bad status (like 404 Not Found or 500 Server Error).
        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("API request timed out")

    except requests.exceptions.ConnectionError:
        print("Unable to connect to API")

    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error)

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)