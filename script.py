import requests
import os
import csv
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")

LIMIT = 1000
url = f"https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}"

response = requests.get(url)

tickers = []
data = response.json()

for ticker in data['results']:
    tickers.append(ticker)

while True:
    next_url = data.get("next_url")
    results = data.get("results")

    if not next_url or not results:
        break

    print("requesting next page", next_url)

    response = requests.get(next_url + f"&apiKey={POLYGON_API_KEY}")
    data = response.json()

    tickers.extend(data.get("results", []))

example_ticker = {'ticker': 'A', 'name': 'Agilent Technologies Inc.', 'market': 'stocks', 'locale': 'us', 'primary_exchange': 'XNYS', 'type': 'CS', 'active': True, 'currency_name': 'usd', 'cik': '0001090872', 'composite_figi': 'BBG000C2V3D6', 'share_class_figi': 'BBG001SCTQY4', 'last_updated_utc': '2025-12-25T07:06:19.285252998Z'}

# Write tickers to CSV
fieldnames = list(example_ticker.keys())
output_csv = "tickers.csv"
with open(output_csv, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for t in tickers:
        row = {key: t.get(key, '') for key in fieldnames}
        writer.writerow(row)

print(f"Wrote {len(tickers)} rows to {output_csv}")