import requests
import json
import time

# ======= CONFIG ========
COVALENT_API_KEY = ""
TOKEN_ADDRESS = ""
OUTPUT_FILE = "holders.json"

def fetch_holders():
    url = f"https://api.covalenthq.com/v1/base-mainnet/tokens/{TOKEN_ADDRESS}/token_holders/"
    page_number = 0
    all_holders = []

    while True:
        params = {
            "page-size": 1000,  # max per page
            "page-number": page_number,
            "key": COVALENT_API_KEY
        }

        print(f"\n=== Fetching page {page_number} ===")
        response = requests.get(url, params=params)
        data = response.json()

        # Debug
        if "data" not in data or "items" not in data["data"]:
            print(f" response: {json.dumps(data, indent=2)}")
            break

        holders = data["data"]["items"]
        if not holders:
            print("No more pages.")
            break

        for h in holders:
            all_holders.append({
                "address": h["address"],
                "balance": h["balance"]
            })

        print(f"Collected {len(all_holders)} holders so far...")
        page_number += 1
        time.sleep(0.2)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(all_holders, f, indent=2)

    print(f"\n Finished. Saved {len(all_holders)} holders to {OUTPUT_FILE}")

if name == "main":
    fetch_holders()
