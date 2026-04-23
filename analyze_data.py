import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for plots
sns.set_theme(style="whitegrid")

def analyze():
    # 1. Load Fear/Greed Data
    print("Loading sentiment data...")
    fg_df = pd.read_csv('fear_greed_index.csv')
    fg_df['date'] = pd.to_datetime(fg_df['date'])
    fg_df['date_only'] = fg_df['date'].dt.date

    # 2. Load Historical Trader Data
    print("Loading historical trader data...")
    # Use standard library to read headers if needed, but here we know them
    # Account,Coin,Execution Price,Size Tokens,Size USD,Side,Timestamp IST,Start Position,Direction,Closed PnL,Transaction Hash,Order ID,Crossed,Fee,Trade ID,Timestamp
    try:
        trade_df = pd.read_csv('historical_data.csv')
    except Exception as e:
        print(f"Error reading historical_data.csv: {e}")
        return

    # Check for correct column names (handling potential case sensitivity)
    cols = trade_df.columns.tolist()
    print(f"Columns in historical_data: {cols}")
    
    pnl_col = 'Closed PnL' if 'Closed PnL' in cols else 'closedPnL'
    time_col = 'Timestamp' if 'Timestamp' in cols else 'time'
    acc_col = 'Account' if 'Account' in cols else 'account'
    size_col = 'Size USD' if 'Size USD' in cols else 'size'

    # Convert Timestamp to datetime
    # The data shows 1.73E+12 which is milliseconds
    trade_df['dt'] = pd.to_datetime(trade_df[time_col], unit='ms', errors='coerce')
    trade_df['date_only'] = trade_df['dt'].dt.date

    print(f"Historical data rows: {len(trade_df)}")
    print(f"Sentiment data rows: {len(fg_df)}")

    # 3. Merge Data
    print("Merging datasets...")
    merged_df = pd.merge(trade_df, fg_df[['date_only', 'value', 'classification']], on='date_only', how='inner')
    print(f"Merged data rows: {len(merged_df)}")

    if len(merged_df) == 0:
        print("Warning: No matching dates found between sentiment and trade data.")
        # Check date ranges
        print(f"Trade date range: {trade_df['date_only'].min()} to {trade_df['date_only'].max()}")
        print(f"Sentiment date range: {fg_df['date_only'].min()} to {fg_df['date_only'].max()}")
        return

    # 4. Trader Performance vs Sentiment
    # Clean numeric columns
    merged_df[pnl_col] = pd.to_numeric(merged_df[pnl_col], errors='coerce').fillna(0)
    merged_df[size_col] = pd.to_numeric(merged_df[size_col], errors='coerce').fillna(0)

    # Performance metrics per sentiment category
    perf_by_sentiment = merged_df.groupby('classification').agg({
        pnl_col: ['sum', 'mean', 'count'],
        size_col: 'mean'
    }).reset_index()
    
    perf_by_sentiment.columns = ['Sentiment', 'Total_PnL', 'Avg_PnL', 'TradeCount', 'Avg_Size_USD']
    
    # Calculate Win Rate
    merged_df['is_win'] = merged_df[pnl_col] > 0
    win_rate = merged_df.groupby('classification')['is_win'].mean().reset_index()
    win_rate.columns = ['Sentiment', 'WinRate']
    
    perf_by_sentiment = pd.merge(perf_by_sentiment, win_rate, on='Sentiment')

    print("\n--- Performance Summary by Sentiment ---")
    print(perf_by_sentiment)

    # 5. Visualizations
    plt.figure(figsize=(10, 6))
    sns.barplot(data=perf_by_sentiment, x='Sentiment', y='Total_PnL', palette='magma')
    plt.title('Total Closed PnL by Market Sentiment')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('total_pnl_sentiment.png')

    plt.figure(figsize=(10, 6))
    sns.barplot(data=perf_by_sentiment, x='Sentiment', y='WinRate', palette='viridis')
    plt.title('Win Rate by Market Sentiment')
    plt.ylim(0, 1)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('win_rate_sentiment.png')

    # 6. Correlation check
    # PnL vs Fear Greed Value
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=merged_df.sample(min(len(merged_df), 10000)), x='value', y=pnl_col, alpha=0.3)
    plt.title('PnL vs Fear/Greed Index Value (Sampled)')
    plt.savefig('pnl_vs_value.png')

    # 7. Deliver Insights
    with open('analysis_report.md', 'w') as f:
        f.write("# Trading Performance vs Market Sentiment Analysis\n\n")
        f.write("## Overview\n")
        f.write(f"Analyzed {len(merged_df)} trades merged with Bitcoin Fear/Greed Index data.\n\n")
        
        f.write("## Performance Summary\n")
        f.write(perf_by_sentiment.to_markdown(index=False) + "\n\n")
        
        f.write("## Key Insights\n")
        
        # Determine best performing sentiment
        best_pnl_idx = perf_by_sentiment['Total_PnL'].idxmax()
        best_winrate_idx = perf_by_sentiment['WinRate'].idxmax()
        
        f.write(f"1. **Highest Profitability**: Traders generated the most cumulative profit during **{perf_by_sentiment.loc[best_pnl_idx, 'Sentiment']}** sentiment.\n")
        f.write(f"2. **Highest Win Rate**: The best win rate of **{perf_by_sentiment.loc[best_winrate_idx, 'WinRate']:.2%}** was observed during **{perf_by_sentiment.loc[best_winrate_idx, 'Sentiment']}**.\n")
        
        # Check volume
        most_trades_idx = perf_by_sentiment['TradeCount'].idxmax()
        f.write(f"3. **Trading Activity**: Most trading activity occurred during **{perf_by_sentiment.loc[most_trades_idx, 'Sentiment']}** sentiment, with {perf_by_sentiment.loc[most_trades_idx, 'TradeCount']} trades.\n")
        
        f.write("\n## Visualizations\n")
        f.write("![Total PnL](total_pnl_sentiment.png)\n")
        f.write("![Win Rate](win_rate_sentiment.png)\n")

    print("\nAnalysis complete. Report saved to analysis_report.md")

if __name__ == "__main__":
    analyze()
