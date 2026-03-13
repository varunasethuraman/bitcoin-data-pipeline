import requests
import csv 
from datetime import datetime

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

response = requests.get(url)

data = response.json()

price = data["bitcoin"]["usd"]

#print("Bitcoin price today is: " , price)

date = datetime.now().strftime("%Y-%m-%d")

with open("bitcoinprice_csv","a",newline="") as file:
    writer= csv.writer(file)
    writer.writerow([date,price])

print(f"Bitcoin price saved: {date} → ${price}")