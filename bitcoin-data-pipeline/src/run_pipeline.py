from collect_data import collect_bitcoin_price
from analyze_data import analyze_data

def run_pipeline():
    collect_bitcoin_price()
    analyze_data()

if __name__ == "__main__":
    run_pipeline()