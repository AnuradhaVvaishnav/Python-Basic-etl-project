import requests
from app.config.settings import (
    AIRTABLE_BASE_URL,
    AIRTABLE_API_VERSION,
    AIRTABLE_BASE_ID,
    AIRTABLE_TABLE,
    AIRTABLE_TOKEN
)

URL = f"{AIRTABLE_BASE_URL}/{AIRTABLE_API_VERSION}/{AIRTABLE_BASE_ID}/{AIRTABLE_TABLE}"

HEADERS = {
    "Authorization": f"Bearer {AIRTABLE_TOKEN}",
    "Content-Type": "application/json"
}

def fetch_all_records():
    records = []
    offset = None

    while True:
        params = {}
        if offset:
            params["offset"] = offset

        response = requests.get(URL, headers=HEADERS, params=params)
        response.raise_for_status()

        data = response.json()
        records.extend(data.get("records", []))
        offset = data.get("offset")

        if not offset:
            break

    return records
