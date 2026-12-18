# Week 2 FAQ

**1. `searchsorted` gives a position, but how do I get the date back?**
`returns.index[pos]` is the trading date at that position. If the announcement date is a holiday, this is the next trading day. Print both and compare.

**2. My estimation window has the wrong length.**
`returns.iloc[pos-130 : pos-10]` gives days -130 to -11, which is exactly 120 rows. In Python, the end of a slice is **not** included. Check with `len(...)`.

**3. `polyfit` returns two numbers. Which is which?**
`np.polyfit(x, y, 1)` returns `(slope, intercept)`. The slope is **beta** and the intercept is **alpha**.

**4. I get an error for the first or last event.**
An event near the start of the data lacks 130 earlier days, and an event very near today may lack days after it. Skip an event if the window does not fit and write down which ones you skipped.

**5. AR values look tiny, like 0.003.**
These are percentages written as decimals. 0.003 means 0.3%. You can multiply by 100 for display.

**6. The first event has no results.**
The first event is 4 Oct 2016. If your data starts in 2015 it fits. If you downloaded only a few years of data, download from 2015.

**7. Dates in the CSV are strings.**
Use `pd.read_csv(..., parse_dates=["date"])`.

**8. yfinance returns an empty table or a multi-level column error.**
See the Week 1 FAQ. You can also load the backup CSVs from `week1/data/`.

**9. Two events have overlapping windows. Should I remove one?**
No. Keep both and mention it as a limitation.

**10. Should I use log returns or simple returns?**
Simple returns, so that your numbers match everyone else's.

*More entries will be added as questions come in.*
