"""Download Nifty 50 and Bank Nifty prices and save them as CSV backups."""
import pandas as pd
import yfinance as yf

TICKERS = {"nifty50_prices.csv": "^NSEI", "banknifty_prices.csv": "^NSEBANK"}

for filename, ticker in TICKERS.items():
    df = yf.download(ticker, start="2015-01-01", progress=False, auto_adjust=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.index.name = "Date"
    df.to_csv(filename)
    print(f"{ticker}: saved {len(df)} rows to {filename}")
