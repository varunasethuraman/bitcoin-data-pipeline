import pandas as pd
from config import DATA_PATH


def analyze_data():
    df = pd.read_csv(DATA_PATH)

    print("\nBitcoin Price Dataset:")
    print(df)

    avg_price = df["price_usd"].mean()
    max_price = df["price_usd"].max()
    min_price = df["price_usd"].min()

    print("\nAnalysis Results:")
    print(f"Average Price: ${avg_price:.2f}")
    print(f"Highest Price: ${max_price}")
    print(f"Lowest Price: ${min_price}")


if __name__ == "__main__":
    analyze_data()