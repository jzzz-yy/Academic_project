/*
Running some queries to check the data, how its look and some insights.
*/

SELECT * FROM market_snapshot LIMIT 5;

--Most Volatile Assets (Top 10 by 24h Price Swing)
SELECT
    market_cap_rank,
    name,
    symbol,
    ROUND(current_price, 4) AS price_usd,
    volatility_24h_pct,
    ROUND(price_change_percentage_24h, 2) AS change_24h_pct
FROM market_snapshot
ORDER BY volatility_24h_pct DESC
LIMIT 10;

/*Liquidity Health (Volume-to-Market-Cap Ratio)
To Identifies actively traded coins vs. stagnant holdings.*/
SELECT
    name,
    symbol,
    ROUND(market_cap / 1e9, 2) AS market_cap_billions,
    ROUND(total_volume / 1e9, 2) AS volume_24h_billions,
    ROUND(volume_to_mcap_ratio * 100, 2) AS turnover_rate_pct
FROM market_snapshot
ORDER BY volume_to_mcap_ratio DESC
LIMIT 10;

/*All-Time High (ATH) Drawdown Segmentation (CTE + CASE WHEN)
Groups the top 50 coins by how far they are currently trading below their All-Time High.*/
WITH drawdown_buckets AS (
    SELECT
        name,
        symbol,
        ath_change_percentage,
        CASE
            WHEN ath_change_percentage >= -10 THEN 'Near ATH (0% to -10%)'
            WHEN ath_change_percentage >= -30 THEN 'Moderate Dip (-10% to -30%)'
            WHEN ath_change_percentage >= -60 THEN 'Deep Drawdown (-30% to -60%)'
            ELSE 'Severe Drawdown (Below -60%)'
        END AS recovery_tier
    FROM market_snapshot
)
SELECT
    recovery_tier,
    COUNT(*) AS coin_count,
    ROUND(AVG(ath_change_percentage), 2) AS avg_drawdown_pct
FROM drawdown_buckets
GROUP BY recovery_tier
ORDER BY avg_drawdown_pct DESC;