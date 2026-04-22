import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.simplefilter(action='ignore', category=FutureWarning)

sentiment_df = pd.read_csv('sentiment_data.csv')
trader_df = pd.read_csv('trader_data.csv')

sentiment_df.columns = [c.strip().lower() for c in sentiment_df.columns]
trader_df.columns = [c.strip().lower() for c in trader_df.columns]

sentiment_df['date'] = pd.to_datetime(sentiment_df['date']).dt.date
trader_df['date'] = pd.to_datetime(trader_df['timestamp ist'], dayfirst=True).dt.date

daily_metrics = trader_df.groupby(['account', 'date']).agg(
    total_pnl=('closed pnl', 'sum'),
    avg_trade_size=('size usd', 'mean'),
    trade_count=('trade id', 'count')
).reset_index()

daily_metrics['win_rate'] = trader_df.groupby(['account', 'date'])['closed pnl'].apply(lambda x: (x > 0).mean()).values

merged_data = pd.merge(daily_metrics, sentiment_df, on='date', how='inner')

trader_totals = merged_data.groupby('account')['trade_count'].sum().reset_index()
trader_totals['segment'] = np.where(trader_totals['trade_count'] > trader_totals['trade_count'].median(), 'Frequent Trader', 'Infrequent Trader')
merged_data = merged_data.merge(trader_totals[['account', 'segment']], on='account')

sns.set_theme(style="whitegrid")

plt.figure(figsize=(10, 6))
sns.boxplot(data=merged_data, x='classification', y='total_pnl', hue='classification', palette='Set2', legend=False)
plt.title('Daily PnL Distribution: Fear vs Greed')
plt.savefig('pnl_sentiment.png')

plt.figure(figsize=(10, 6))
sns.barplot(data=merged_data, x='segment', y='total_pnl', hue='classification', palette='viridis')
plt.title('Segment Performance across Sentiments')
plt.savefig('segment_results.png')

print("Analysis complete. Files saved.")