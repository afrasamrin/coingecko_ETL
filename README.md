# CoinGecko ETL Pipeline

An end-to-end ETL pipeline built with Python that:
- Extracts live cryptocurrency data from CoinGecko API
- Transforms and cleans data using Pandas
- Loads data into Google BigQuery
- Generates a summary CSV of top 10 coins by market cap

## Tech Stack
- Python
- Pandas
- Google Cloud BigQuery
- CoinGecko API
- python-dotenv

## Setup
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your Google Cloud credentials JSON file
4. Run: `python data_ETL.py`