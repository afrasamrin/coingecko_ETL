import os
import requests
import pandas as pd
from google.cloud import bigquery

def extract():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "inr",
        "order": "market_cap_desc",
        "per_page": 50,
        "page": 1
    }
    res = requests.get(url, params=params)
    return res.json()

def transform(data):
    df = pd.DataFrame(data)
    df = df[["id", "name", "symbol", "current_price", 
             "market_cap", "total_volume", "price_change_percentage_24h"]]
    return df

def load(df):
    df.to_csv("crypto_data.csv", index=False)
    print("Saved! Shape:", df.shape)

# Run ETL
raw = extract()
df = transform(raw)
load(df)
print(df.head())




# ---- AUTH ----
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "coingecko-tel-56f1c6f40732.json"  # path to your downloaded JSON key

# ---- EXTRACT ----
def extract():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "inr",
        "order": "market_cap_desc",
        "per_page": 50,
        "page": 1
    }
    res = requests.get(url, params=params)
    print("Extract status:", res.status_code)
    return res.json()

# ---- TRANSFORM ----
def transform(data):
    df = pd.DataFrame(data)
    df = df[["id", "name", "symbol", "current_price",
             "market_cap", "total_volume", "price_change_percentage_24h"]]
    df.columns = ["id", "name", "symbol", "current_price",
                  "market_cap", "total_volume", "price_change_pct_24h"]
    print("Transform done. Shape:", df.shape)
    return df

# ---- LOAD ----
def load_to_bigquery(df, table_id):
    client = bigquery.Client()
    
    job_config = bigquery.LoadJobConfig(
        autodetect=True,
        write_disposition="WRITE_TRUNCATE"
    )
    
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    print(" Loaded to BigQuery:", table_id)
    print("Rows loaded:", len(df))


def generate_summary_csv(df, filepath="crypto_summary.csv"):
    top_coins = df.sort_values("market_cap", ascending=False).head(10)
    top_coins.to_csv(filepath, index=False)
    print("Summary saved to", filepath)


# ---- RUN ETL ----
if __name__ == "__main__":
    raw = extract()
    df = transform(raw)
    load_to_bigquery(df, "coingecko-tel.crypto_data.coin_markets")
    generate_summary_csv(df)