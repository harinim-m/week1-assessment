import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
DATA, REPORTS = ROOT / "data", ROOT / "reports"
URL = "https://jsonplaceholder.typicode.com/users"


def process_files():
    with (DATA / "employees.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["id"], r["salary"] = int(r["id"]), int(r["salary"])

    (REPORTS / "employees.json").write_text(json.dumps(rows, indent=2))

    high = [r for r in rows if r["salary"] > 50000]
    with (REPORTS / "high_earners.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(high)
    print(f"Rows read: {len(rows)} | High earners: {len(high)}")


def get(url):
    """GET with a timeout. Returns None if the request fails."""
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 404:
            print(f"/{url.split('/', 3)[3]} -> 404 Not found")
            return None
        response.raise_for_status()
        return response
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Connection error")
    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e)
    return None


def call_api():
    response = get(URL)
    if response is not None:
        users = response.json()
        for u in users[:3]:
            print(f"{u.get('id')} - {u.get('name')} - {u.get('email')}")
        # .get() with defaults is safe when a nested key is missing
        parsed = [
            {"id": u.get("id"), "name": u.get("name"),
             "city": u.get("address", {}).get("city", "Unknown")}
            for u in users
        ]
        (REPORTS / "users.json").write_text(json.dumps(parsed, indent=2))
        print("Saved reports/users.json")
    get(URL + "/9999")


def main():
    load_dotenv(ROOT / ".env")
    # never print the key itself
    print("API_KEY loaded:", bool(os.getenv("API_KEY")))
    REPORTS.mkdir(exist_ok=True)
    process_files()
    call_api()


if __name__ == "__main__":
    main()