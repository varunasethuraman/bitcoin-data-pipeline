# Bitcoin Data Pipeline

This project is a simple data engineering pipeline that collects Bitcoin price data from an API, stores it in a CSV file, and performs basic analysis using Python.

## Project Structure

bitcoin-data-pipeline/
│
├── data/                 # Stored Bitcoin price data
├── src/                  # Source code
│   ├── collect_data.py   # Collect data from API
│   ├── analyze_data.py   # Analyze stored data
│   ├── config.py         # Configuration variables
│   └── run_pipeline.py   # Run the full pipeline
│
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation

## Technologies Used

- Python
- Requests
- Pandas
- CSV storage
- REST API

## Pipeline Steps

1. Fetch Bitcoin price from CoinGecko API
2. Store the data in a CSV file
3. Analyze price statistics

## How to Run

Install dependencies:

```bash
py -m pip install -r requirements.txt

py src/run_pipeline.py