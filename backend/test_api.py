import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_apply():
    print("Testing /apply...")
    data = {
        "firstName": "John",
        "lastName": "Doe",
        "email": "john@example.com",
        "phone": "1234567890",
        "dob": "2005-05-15",
        "entranceScore": "180",
        "boardMarks": "92.5",
        "programPreference": "Computer Science (CSE)"
    }
    response = requests.post(f"{BASE_URL}/apply", json=data)
    print(response.status_code, response.json())

def test_merit_and_allocation():
    print("\nTesting /admin/run-allocation...")
    response = requests.post(f"{BASE_URL}/admin/run-allocation")
    print(response.status_code, response.json())

def test_get_merit_list():
    print("\nTesting /merit-list...")
    response = requests.get(f"{BASE_URL}/merit-list")
    print(response.status_code, response.json())

def test_get_seats():
    print("\nTesting /seat-status...")
    response = requests.get(f"{BASE_URL}/seat-status")
    print(response.status_code, response.json())

if __name__ == "__main__":
    try:
        test_apply()
        test_merit_and_allocation()
        test_get_merit_list()
        test_get_seats()
    except Exception as e:
        print(f"Error: {e}")
