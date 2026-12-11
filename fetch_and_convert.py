import csv
import json
from datetime import date, timedelta
import requests

START_DATE = date(2022, 1, 1)
END_DATE = date(2022, 12, 31)
VALCODES = ["USD", "EUR"]
BASE_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

json_records = []
csv_rows = []

current_date = START_DATE
while current_date <= END_DATE:
    date_param = current_date.strftime("%Y%m%d")
    for code in VALCODES:
        url = f"{BASE_URL}?valcode={code}&date={date_param}&json"
        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            payload = response.json()
        except requests.RequestException as exc:
            print(f"Request error for {code} on {date_param}: {exc}")
            continue

        if isinstance(payload, list) and len(payload) > 0:
            entry = payload[0]
            json_records.append(entry)
            csv_rows.append({
                "date": entry.get("exchangedate"),
                "currency_code": entry.get("cc"),
                "currency_name": entry.get("txt"),
                "rate_uah": entry.get("rate"),
            })

    current_date += timedelta(days=1)

json_filename = "nbu_rates_2022.json"
with open(json_filename, "w", encoding="utf-8") as f_json:
    json.dump(json_records, f_json, ensure_ascii=False, indent=2)

csv_filename = "exchange_rates_2022.csv"
fieldnames = ["date", "currency_code", "currency_name", "rate_uah"]
with open(csv_filename, "w", newline="", encoding="utf-8") as f_csv:
    writer = csv.DictWriter(f_csv, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(csv_rows)

print(f"JSON records fetched: {len(json_records)}")
print(f"Saved JSON file: {json_filename}")
print(f"Saved CSV file: {csv_filename} ({len(csv_rows)} rows)")
