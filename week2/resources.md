# Week 2 Resources

Work through these in order. Check each link and search term before you rely on it, since pages move.

## 1. What an event study is

- Search Investopedia for **"event study"** and read one short article.
- Optional deeper read: **MacKinlay (1997), "Event Studies in Economics and Finance", Journal of Economic Literature.** This is the classic overview. Read the first sections only, on the idea of event, estimation and event windows.

## 2. Linear regression and beta (for the market model)

- **StatQuest** on YouTube: search for "StatQuest linear regression" and watch one video to understand what a fitted line is.
- Search Investopedia for **"beta"** (the beta of a stock or index with respect to the market).
- `numpy.polyfit` documentation: https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html (you only need the straight-line case, degree 1)

## 3. Working with time windows in pandas

- pandas user guide on window functions (rolling): https://pandas.pydata.org/docs/user_guide/window.html
- Slicing with `.iloc` and `searchsorted`: see the pandas documentation for `Index.searchsorted` (used in the notebook to find the event day).

## 4. Volatility (revision from Week 1)

- Re-read your Week 1 notebook sections on returns and rolling volatility.

## 5. The RBI and its policy committee

- RBI's Monetary Policy page: https://www.rbi.org.in/scripts/annualpolicy.aspx (statements, resolutions and the meeting schedule)
- Search Investopedia for **"repo rate"** and **"monetary policy committee"**.
- You do not need to read full RBI statements yet. We use them in Week 4.

## 6. The data

- `data/rbi_policy_dates.csv` in this folder is the list of announcements. Read `data/README.md` to know what each column means and what is not included.

## Tips

- Do not try to memorise formulas. Understand the **picture** (windows, expected vs actual) and let the code do the arithmetic.
- Do Part D of the notebook slowly. If you understand that one example, the rest of the week is just a loop.
