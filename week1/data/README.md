# Backup Data

Use this folder only if `yfinance` fails to download.

Files (added by the mentor):
- `nifty50_prices.csv`
- `banknifty_prices.csv`

Columns: `Date, Open, High, Low, Close, Adj Close, Volume`

Load them like this:
```python
import pandas as pd
nifty = pd.read_csv("data/nifty50_prices.csv", index_col="Date", parse_dates=True)
```

To regenerate them (mentor), run: `python download_data.py`
