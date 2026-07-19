import requests
import json
import csv
import time


URL = "https://hamrobazaar.com/api/products/search"


headers = {
    "Accept": "*/*",
    "Content-Type": "application/json",
    "Origin": "https://hamrobazaar.com",
    "Referer": "https://hamrobazaar.com/search/product?q=iphone",
    "User-Agent": "Mozilla/5.0"
}


# DEVICE ID (important)

device_id = "2afce508-e0df-4de3-887a-b0a53b20ce4e"


# STORAGE

all_items = []


# LIMIT PAGES HERE

MAX_PAGES = 10
page = 1


# SCRAPING LOOP

while page <= MAX_PAGES:

    print(f"Fetching page {page}...")

    payload = {
        "pageNumber": page,
        "pageSize": 27,
        "latitude": 0,
        "longitude": 0,
        "deviceId": device_id,
        "isHBSelect": False,
        "deviceSource": "web",
        "searchParams": {
            "searchValue": "iphone",
            "searchBy": "",
            "searchByDistance": 0
        },
        "filterParams": {
            "condition": 0,
            "priceFrom": 0,
            "priceTo": 0,
            "isPriceNegotiable": None,
            "category": "",
            "categoryIds": "",
            "brand": "",
            "brandIds": "",
            "advanceFilter": ""
        }
    }

    try:
        response = requests.post(URL, headers=headers, json=payload)

        if response.status_code != 200:
            print(f"HTTP error on page {page}: {response.status_code}")
            break

        data = response.json()

        items = data.get("data") or data.get("results") or []

        if not items:
            print(f"No data found on page {page}")
            break

        for item in items:
            all_items.append({
                "title": item.get("title"),
                "price": item.get("price"),
                "location": item.get("location"),
                "url": "https://hamrobazaar.com/detail/" + str(item.get("id"))
            })

    except Exception as e:
        print(f"Error on page {page}:", e)
        break

    page += 1
    time.sleep(1)


with open("iphone.json", "w", encoding="utf-8") as f:
    json.dump(all_items, f, indent=4, ensure_ascii=False)


with open("iphone.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price", "location", "url"])
    writer.writeheader()
    writer.writerows(all_items)

print(f"\n Done! Total items scraped: {len(all_items)}")