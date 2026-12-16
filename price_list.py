import os
import requests

API = "https://api.soldgraph.com"
HEADERS = {"Authorization": f"Bearer {os.environ['SOLDGRAPH_KEY']}"}
items = ["sony wh-1000xm5", "bose qc45", "airpods max"]

body = {"defaults": {"endpoint": "ebay/sold", "count": 200}, "searches": [{"q": q} for q in items]}
batch = requests.post(f"{API}/v1/batches", json=body, headers=HEADERS, timeout=60).json()
if "batch_id" not in batch:
    raise RuntimeError(batch.get("error"))
while batch["status"] == "pending":
    batch = requests.get(f"{API}/v1/batches/{batch['batch_id']}", params={"wait": 20}, headers=HEADERS, timeout=60).json()
for item in batch["items"]:
    print(item["q"], item["status"], (item.get("summary") or {}).get("median"))
