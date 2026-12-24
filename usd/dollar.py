import requests
import json

try:
    response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
except Exception as e:
    print(f"чет не так {e}")
    exit(1)

data = json.loads(response.text)

filtered = {
    "usd": data["Valute"]["USD"],
    "eur": data["Valute"]["EUR"],
    "timestamp": data["Timestamp"]
}
with open("usd/course.json", "w", encoding="utf-8") as f:
    json.dump(filtered, f, ensure_ascii=False, indent=2)

usd_value = filtered["usd"]["Value"]
eur_value = filtered["eur"]["Value"]

print(f"💵 USD: {usd_value} ₽")
print(f"💶 EUR: {eur_value} ₽")