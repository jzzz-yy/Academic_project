import sqlite3
from datetime import datetime, timezone
import requests
import pandas as pd

# Fetch live market data from CoinGecko Public API
URL = "https://api.coingecko.com/api/v3/coins/markets"
PARAMS = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 50,
    "page": 1,
    "sparkline": "false",
    "price_change_percentage": "24h"
}

response = requests.get(URL, params=PARAMS, timeout=15)
response.raise_for_status()
raw_data = response.json()

# selecting some high value columns from it
columns_to_keep = [
    "id", "symbol", "name", "current_price", "market_cap",
    "market_cap_rank", "total_volume", "high_24h", "low_24h",
    "price_change_percentage_24h", "ath", "ath_change_percentage"
]
df = pd.DataFrame(raw_data)[columns_to_keep]

# Cleaning & engineering some key analytical metrics
df["symbol"] = df["symbol"].str.upper()
df["fetched_at_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

# Intraday volatility%: what percent the value jump from lowest value. (High-Low) in 24h / 24h Low * 100
df["volatility_24h_pct"] = ((df["high_24h"] - df["low_24h"]) / df["low_24h"] * 100).round(2)

# Liquidity ratio of currency 24h Trading Volume / Market Cap
df["volume_to_mcap_ratio"] = (df["total_volume"] / df["market_cap"]).round(4)

# Save into SQLite database to get some infomation.
conn = sqlite3.connect("crypto_market.db")
df.to_sql("market_snapshot", conn, if_exists="replace", index=False)
conn.close()

print(f"Successfully fetched {len(df)} coins and saved to crypto_market.db!")