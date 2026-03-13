import pandas as pd

data = pd.read_csv("bitcoinprice_csv",names=["date","price"])

print("Dataset : ")
print(data)

print("\nAverage price:")
print(data["price"].mean())

print("\nHighest price:")
print(data["price"].max())

print("\nLowest price:")
print(data["price"].min())