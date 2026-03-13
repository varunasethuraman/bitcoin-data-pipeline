import requests
import csv
from datetime import datetime
import os
from config import DATA_PATH

def collect_bitcoin_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

    response = requests.get(url)
    data = response.json()

    price = data["bitcoin"]["usd"]
    date = datetime.now().strftime("%Y-%m-%d")

    file_exists = os.path.isfile(DATA_PATH)

    with open(DATA_PATH, "a", newline="") as file:
        writer = csv.writer(file)

        # Add header if file is new
        if not file_exists:
            writer.writerow(["date", "price_usd"])

        writer.writerow([date, price])

    print(f"Saved: {date} -> ${price}")


if __name__ == "__main__":
    collect_bitcoin_price()