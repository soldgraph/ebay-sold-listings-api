# eBay Sold Listings API (Python)

Get **eBay sold listings** in Python: sold price, sold date, shipping, condition and a link on every row, plus the median, low and high sold price for the whole page. It works on 8 eBay country sites and returns up to 200 sales per call.

eBay retired `findCompletedItems` (the Finding API) in February 2025, and its Browse API only returns active listings. These scripts use the [Soldgraph API](https://soldgraph.com/ebay-sold-listings-python?utm_source=github&utm_campaign=ebay-sold-listings-api) instead. You need one API key and no eBay developer account.

## Quick start

1. Get a free key at [soldgraph.com](https://soldgraph.com/signup?utm_source=github&utm_campaign=ebay-sold-listings-api). The free plan includes 100 requests every month, and no card is needed.
2. Install and run:

```bash
pip install -r requirements.txt
export SOLDGRAPH_KEY=sg_your_key
python ebay_sold.py
```

It prints how many sales it found, the median, low and high sold price, and the first 10 sales with their date and price.

## The scripts

| File | What it does |
|---|---|
| [`ebay_sold.py`](ebay_sold.py) | Searches eBay sold listings for one keyword, waits for the result and prints the median sold price and the first 10 sales. |
| [`price_list.py`](price_list.py) | Prices a list of items in one batch and prints each one's median sold price. |

## How it works

```
GET https://api.soldgraph.com/v1/ebay/sold?q=nintendo+switch+oled&count=200
Authorization: Bearer sg_your_key
```

- A search that isn't cached returns **202** with `status: "pending"` and a `poll_url`. Poll `https://api.soldgraph.com` + `poll_url` with `?wait=20` until `status` is `complete` or `failed`. `ebay_sold.py` does this for you.
- The sales are in `result.data`. The page's median, low and high are in `result.summary`.
- A failed search costs nothing. Results are cached for 15 minutes.

## Options

| Parameter | Values |
|---|---|
| `q` | Your search, for example `nintendo switch oled` |
| `country` | `us` (default), `uk`, `ca`, `au`, `de`, `fr`, `it`, `es`. Prices come back in that site's currency. |
| `count` | `200` for up to 200 rows a page, or leave it out for 40 |
| `seller` | An eBay seller's username, to see what one seller sold |
| `condition`, `sort`, `buying_format`, `category_id` | Filters, see the [API reference](https://soldgraph.com/docs/api/sold?utm_source=github&utm_campaign=ebay-sold-listings-api) |

Sold prices cover about the last 90 days, which is what eBay shows.

## Errors

- `401`: the key is missing or wrong.
- `429` `rate_limited` or `too_many_pending`: wait a few seconds and retry. Send an `Idempotency-Key` header so a retried search is never charged twice.
- `429` `quota_exceeded`: your monthly allowance ran out.

## More

- [Poshmark and Mercari sold listings](https://soldgraph.com/docs?utm_source=github&utm_campaign=ebay-sold-listings-api) use the same pattern: `/v1/poshmark/sold` and `/v1/mercari/sold`.
- Use it from Claude, Cursor or VS Code with the hosted MCP server: [soldgraph/ebay-sold-listings-mcp-server](https://github.com/soldgraph/ebay-sold-listings-mcp-server).
- More examples in Node, curl and Google Sheets: [soldgraph/soldgraph-examples](https://github.com/soldgraph/soldgraph-examples).

Soldgraph is not affiliated with eBay.
