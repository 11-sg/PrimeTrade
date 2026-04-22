
# **Primetrade.ai Data Science Challenge: Trader Sentiment & Performance**

## **Project Overview**
This project analyzes the relationship between Bitcoin market sentiment (Fear/Greed Index) and trader behavior on the Hyperliquid platform. 
By processing over **211,000 individual trades**, this analysis identifies how market mood shifts impact profitability and trade frequency across different account archetypes.

## **Dataset Summary**
* **Bitcoin Market Sentiment**: 2,644 daily records classifying market mood (Fear, Greed, Neutral, etc.).
* **Historical Trader Data**: 211,224 rows of execution data including prices, side (Buy/Sell), and Closed PnL.
* **Integrity**: Audit confirmed 0 missing values across all critical performance fields.

---

## **Methodology**
1. **Data Preparation**: Cleaned and audited both datasets, ensuring standard naming conventions and removing potential duplicates.
2. **Alignment**: Standardized timestamps to a daily format to align market sentiment data with individual trader execution windows.
3. **Metric Engineering**: Derived key metrics including daily PnL per account, win rates, and average trade sizes to satisfy the core analysis requirements.
4. **Segmentation**: Classified traders into **Frequent** and **Infrequent** segments based on median trade counts to isolate behavioral patterns.

---

## **Key Insights**
* **The Volatility Premium**: Counter-intuitively, the highest average daily PnLs were recorded during **Fear** days ($5,328.82) and **Extreme Fear** days ($4,619.44). This suggests that high-volatility "Fear" environments provide superior profit opportunities for the current trader base.
* **The Greed Trap**: **Frequent Traders** see a massive performance drop-off during **Greed** cycles ($2,293.02) compared to their performance during **Fear** cycles ($6,139.10). This indicates a tendency toward over-trading or "chasing" trends in bullish markets.
* **Segment Stability**: **Infrequent Traders** peak during **Greed** cycles ($6,663.11$), showing that a more patient, less reactive approach is more effective during prolonged bullish sentiment.
* **Win Rate Efficiency**: The highest win rate ($\approx 38.6\%$) was achieved during **Extreme Greed**, pointing to a higher frequency of smaller, consistent wins during peak market euphoria.

---

## **Actionable Strategy Recommendations**
Based on these findings, I propose the following strategy rules:

### **1. Sentiment-Adjusted Risk Scaling**
Since Frequent Traders perform significantly better during high-volatility **Fear** periods, the platform should implement a model that allows higher leverage or position limits for this segment when the Fear/Greed index is below 40.

### **2. The "Greed" Trade Cap**
To mitigate the observed performance drop-off during Greed sentiment, the system should implement an automated "Cool Down" rule for Frequent Traders, capping trade counts when sentiment shifts to **Greed** or **Extreme Greed**.

---

## **Setup & Reproducibility**
To reproduce this analysis:

1. **Install Dependencies**:
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```
2. **Data Placement**: Ensure `sentiment_data.csv` and `trader_data.csv` are in the project root folder.
3. **Run Analysis**:
   ```bash
   python preprocess.py
   ```

## **Output Files**
* `preprocess.py`: The full data pipeline and analysis script.
* `pnl_sentiment.png`: Visual distribution of PnL across market moods.
* `segment_results.png`: Comparative analysis of Frequent vs. Infrequent trader performance.
