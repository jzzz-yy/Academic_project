import sqlite3
import subprocess
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Page Setup
st.set_page_config(page_title="Crypto Market Dashboard", layout="wide")
st.title("Live Crypto Market Analysis")

# 2. Refresh Button (Runs your existing API script on click)
if st.button("Refresh Live Data from CoinGecko"):
    with st.spinner("Fetching latest prices..."):
        subprocess.run([sys.executable, "01_fetch_crypto_data.py"], check=True)
    st.success("Database updated!")

# 3. Load Data from SQLite
conn = sqlite3.connect("crypto_market.db")
df = pd.read_sql_query("SELECT * FROM market_snapshot", conn)
conn.close()

st.caption(f"Last updated (UTC): {df['fetched_at_utc'].iloc[0]}")

# 4. Top KPI Row
col1, col2, col3 = st.columns(3)
col1.metric("Coins Tracked", len(df))
col2.metric("Avg 24h Volatility", f"{df['volatility_24h_pct'].mean():.2f}%")
top_coin = df.loc[df["price_change_percentage_24h"].idxmax()]
col3.metric("Top 24h Gainer", f"{top_coin['symbol']} ({top_coin['price_change_percentage_24h']:.2f}%)")

st.divider()

# 5. Chart 1 & Chart 2 Side-by-Side
left_col, right_col = st.columns(2)

with left_col:
    top_volatile = df.nlargest(10, "volatility_24h_pct").sort_values("volatility_24h_pct")
    fig1 = px.bar(
        top_volatile,
        x="volatility_24h_pct",
        y="name",
        orientation="h",
        title="Top 10 Most Volatile Coins (24h %)",
        labels={"volatility_24h_pct": "24h Volatility (%)", "name": ""},
    )
    st.plotly_chart(fig1)

with right_col:
    fig2 = px.scatter(
        df,
        x="market_cap",
        y="volume_to_mcap_ratio",
        size="total_volume",
        hover_name="name",
        log_x=True,
        title="Liquidity Ratio vs. Market Cap (Log Scale)",
        labels={"market_cap": "Market Cap (USD)", "volume_to_mcap_ratio": "Volume / Market Cap"},
    )
    st.plotly_chart(fig2)

# 6. Chart 3: ATH Drawdown Breakdown
df["recovery_tier"] = pd.cut(
    df["ath_change_percentage"],
    bins=[-100, -60, -30, -10, 10],
    labels=["Severe (<-60%)", "Deep (-30% to -60%)", "Moderate (-10% to -30%)", "Near ATH (0% to -10%)"],
)
tier_counts = df["recovery_tier"].value_counts().reset_index()
tier_counts.columns = ["Recovery Tier", "Coin Count"]

fig3 = px.bar(
    tier_counts,
    x="Recovery Tier",
    y="Coin Count",
    title="All-Time High (ATH) Drawdown Segmentation (Top 50 Coins)",
)
st.plotly_chart(fig3)

# 7. Raw Data Explorer
with st.expander("View Raw SQLite Table"):
    st.dataframe(df)