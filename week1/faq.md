# Common Errors and Fixes

**1. yfinance returns an empty DataFrame**
Try again after a minute (rate limiting is common). Check your internet and the ticker (`^NSEI`, `^NSEBANK`). If it still fails, use the backup CSVs in `data/`.

**2. Column names look strange or are multi-level**
Newer yfinance versions return a column MultiIndex. Flatten it:
```python
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)
```

**3. Dates are not parsed as dates**
When reading a CSV use `pd.read_csv("file.csv", index_col="Date", parse_dates=True)`.
Check with `df.index` (it should say `DatetimeIndex`).

**4. There are gaps on weekends and holidays**
That is expected. The market is closed. Do not fill these gaps.

**5. The first return is NaN**
Correct. There is no previous day to compare with the first row. Drop it with `.dropna()`.

**6. `ModuleNotFoundError`**
Install the package: `!pip install package_name` in Colab, or `pip install package_name` locally.

**7. Plot looks empty or unreadable**
Check that your index is a date index and that you are plotting the right column. Use `plt.figure(figsize=(12, 5))` for a bigger chart.

**8. A cell fails after you edited an earlier one**
Use *Runtime > Restart and run all* in Colab so the cells run in order.

*More entries will be added as questions come in.*
