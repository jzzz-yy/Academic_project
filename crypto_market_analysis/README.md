# Live Crypto Market Analysis (API + SQLite + Streamlit)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

![Crypto Market Dashboard](dashboard_preview.png)

## Project Overview
An end-to-end data pipeline and interactive web dashboard that ingests **live cryptocurrency market data** from the **CoinGecko Public API**, stores snapshots in a local **SQLite** database, runs analytical **SQL** queries, and visualizes market volatility, liquidity health, and All-Time High (ATH) drawdowns using **Plotly** and **Streamlit**.

## Key Questions Answered
1. **Intraday Volatility:** Which top 50 cryptocurrencies experience the largest 24-hour price swings?
2. **Liquidity Health:** How does 24-hour trading volume compare to total market cap (turnover ratio) across assets?
3. **ATH Drawdown Segmentation:** How far are top assets currently trading below their All-Time Highs, and how are they distributed across recovery tiers?

## Tech Stack & Architecture
* **Data Ingestion:** Python (`requests`, `pandas`) fetching JSON from the CoinGecko `/coins/markets` endpoint.
* **Storage & Querying:** SQLite (`crypto_market.db`) with standalone analytical queries (`scripts/02_analysis_queries.sql`) using CTEs and `CASE WHEN` segmentation.
* **Visualization & App:** Interactive **Plotly** charts served through a **Streamlit** web application with on-demand live data refresh.

## Repository Structure
* `scripts/01_fetch_crypto_data.py` — ETL script that pulls live data for the top 50 coins, engineers `volatility_24h_pct` and `volume_to_mcap_ratio`, and writes to SQLite.
* `scripts/02_analysis_queries.sql` — SQL queries for top volatile assets, liquidity ratios, and ATH drawdown tiers.
* `app.py` — Streamlit dashboard reading from SQLite with a one-click live refresh button.
* `preview_of_web` —  How the streamlit web app of this project looks.
* `crypto_market.db` — Pre-populated SQLite snapshot so the app loads immediately.
* `requirements.txt` — Package dependencies for local setup and Streamlit Community Cloud deployment.

## Run Locally
1. Clone the repository:
   ```bash
  git clone https://github.com/jzzz-yy/Academic_project.git
