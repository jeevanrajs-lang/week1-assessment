
import csv
import json
import os
import requests
from dotenv import load_dotenv


with open("data/employees.csv", encoding="utf-8-sig") as f:
    employees = list(csv.DictReader(f))

for e in employees:
    e["salary"] = int(e["salary"])


with open("data/employees.json", "w") as f:
    json.dump(employees, f, indent=4)

high_earners = [e for e in employees if e["salary"] > 50000]


with open("data/high_earners.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

load_dotenv()
api_key = os.getenv("API_KEY")

if api_key:
    print("API key loaded successfully")

url = "https://jsonplaceholder.typicode.com"

try:
    response = requests.get(url + "/users", timeout=5)
    response.raise_for_status()
    users = response.json()

    for user in users[:3]:
        print(f"{user['id']} - {user['name']} - {user['email']}")

    result = []

    for user in users:
        result.append({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        })

    with open("data/users.json", "w") as f:
        json.dump(result, f, indent=4)

    response = requests.get(url + "/users/9999", timeout=5)
    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as e:
    if e.response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        print("HTTP Error:", e)