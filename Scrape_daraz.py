# import requests
# from bs4 import BeautifulSoup
# headers = {
#     "User-Agent": "Mozilla/5.0"
# }
# search = "shampoo"
# url = f"https://www.daraz.com.np/catalog/?q=shampoo"
# response = requests.get(url, headers=headers)
# print(response.status_code)
# soup = BeautifulSoup(response.text, "html.parser")
# print(soup.title)


# -----------------------------------------------------------------------------------------------------------------------------------------------
# Not using beautiful soup

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver = webdriver.Chrome()
# search = "shampoo"
# driver.get(f"https://www.daraz.com.np/catalog/?q={search}")
# products = driver.find_elements(By.CSS_SELECTOR, "div[data-qa-locator='product-item']")
# for p in products:
#     print(p.text)

#-----------------------------------------------------------------------------------------------------------------------------------------------
# using json api then saving in csv from json
import requests
import pandas as pd

# Search keyword
search = "shampoo"

# AJAX endpoint
url = "https://www.daraz.com.np/catalog/"

params = {
    "ajax": "true",
    "isFirstRequest": "true",
    "page": 1,
    "q": search
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/125.0 Safari/537.36",
    "Referer": "https://www.daraz.com.np/",
    "x-kl-ajax-request": "Ajax_Request"
}

response = requests.get(url, params=params, headers=headers)

print("Status Code:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))

# If the response is not JSON, print the beginning and stop
if "application/json" not in response.headers.get("Content-Type", ""):
    print("\nResponse is not JSON.")
    print(response.text[:1000])
    exit()

data = response.json()

# Check JSON structure
try:
    items = data["mods"]["listItems"]
except KeyError:
    print("Could not find product list in JSON.")
    print(data)
    exit()

products = []

for item in items:
    product = {
        "Product Name": item.get("name"),
        "Price": item.get("price"),
        "Original Price": item.get("originalPrice"),
        "Rating": item.get("ratingScore"),
        "Reviews": item.get("review"),
        "Seller": item.get("sellerName"),
        "Location": item.get("location"),
        "Brand": item.get("brandName"),
        "Product URL": (
            "https:" + item.get("productUrl", "")
            if item.get("productUrl", "").startswith("//")
            else item.get("productUrl", "")
        ),
        "Image URL": item.get("image"),
    }

    products.append(product)

df = pd.DataFrame(products)

print(df.head())

csv_name = "daraz_products.csv"
df.to_csv(csv_name, index=False, encoding="utf-8-sig")

print(f"\nSaved {len(df)} products to {csv_name}")
