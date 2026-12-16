import os
import requests

API = "https://api.soldgraph.com"
HEADERS = {"Authorization": f"Bearer {os.environ['SOLDGRAPH_KEY']}"}


def ebay_sold(q, country="us"):
    params = {"q": q, "country": country, "count": 200}
    body = requests.get(f"{API}/v1/ebay/sold", params=params, headers=HEADERS, timeout=60).json()
    # The first call usually returns 202 with a job to poll.
    while body.get("status") == "pending":
        body = requests.get(API + body["poll_url"], params={"wait": 20}, headers=HEADERS, timeout=60).json()
    if body.get("status") != "complete":
        raise RuntimeError(body.get("error"))
    return body["result"]


result = ebay_sold("nintendo switch oled")
s = result["summary"]
print(f"{s['priced_count']} sales, median {s['median']} {s['currency']} (low {s['low']}, high {s['high']})")
for row in result["data"][:10]:
    price = row["displayed_price"] or {}
    print(row["sold_date"], price.get("amount"), row["title"])
