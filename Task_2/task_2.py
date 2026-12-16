import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
EMPLOYEES_CSV = BASE_DIR / "employees.csv"


def process_employees():
    with EMPLOYEES_CSV.open("r", newline="", encoding="utf-8") as file:
        employees = list(csv.DictReader(file))

    with (BASE_DIR / "employees.json").open("w", encoding="utf-8") as file:
        json.dump(employees, file, indent=2)

    high_earners = [
        employee for employee in employees if float(employee["salary"]) > 50000
    ]
    with (BASE_DIR / "high_earners.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=employees[0].keys())
        writer.writeheader()
        writer.writerows(high_earners)

    print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")


def process_users():
    load_dotenv(BASE_DIR / ".env")
    api_key = os.getenv("API_KEY")

    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/users", timeout=5
        )
        response.raise_for_status()
        users = response.json()

        for user in users[:3]:
            print(f"{user.get('id')} - {user.get('name')} - {user.get('email')}")

        # Extract a nested address field while keeping the useful user details.
        parsed_users = [
            {
                "id": user.get("id"),
                "name": user.get("name"),
                "email": user.get("email"),
                "city": user.get("address", {}).get("city"),
            }
            for user in users
        ]
        with (BASE_DIR / "users.json").open("w", encoding="utf-8") as file:
            json.dump(parsed_users, file, indent=2)
    except requests.exceptions.Timeout:
        print("Request timed out while fetching users.")
    except requests.exceptions.ConnectionError:
        print("Could not connect while fetching users.")
    except requests.exceptions.HTTPError as error:
        print(f"Users request failed: {error}")

    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/users/9999", timeout=5
        )
        if response.status_code == 404:
            print("/users/9999 -> 404 Not found")
        else:
            response.raise_for_status()
    except requests.exceptions.Timeout:
        print("Request timed out while checking /users/9999.")
    except requests.exceptions.ConnectionError:
        print("Could not connect while checking /users/9999.")
    except requests.exceptions.HTTPError as error:
        print(f"/users/9999 request failed: {error}")


def main():
    process_employees()
    process_users()


if __name__ == "__main__":
    main()
