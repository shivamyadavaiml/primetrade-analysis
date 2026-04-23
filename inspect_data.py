import pandas as pd

def inspect_data():
    print("--- Fear Greed Index ---")
    fg_df = pd.read_csv('fear_greed_index.csv')
    print(fg_df.head())
    print(fg_df.columns)
    print(fg_df.info())

    print("\n--- Historical Trader Data ---")
    # Historical data might be large, reading first 1000 rows to check schema
    trade_df_head = pd.read_csv('historical_data.csv', nrows=1000)
    print(trade_df_head.head())
    print(trade_df_head.columns)
    print(trade_df_head.info())

if __name__ == "__main__":
    inspect_data()
