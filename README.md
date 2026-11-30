# Reading the RBI, Reading the Market
### Connecting Policy Language to Market Movements

**Winter in Data Science (WiDS) 2026 | Mentor: Kavya Aggarwal  Co-Mentor: Rajit Gupta **

**Domains:** Quantitative Analytics (primary), NLP (secondary)
**Level:** Beginner to intermediate
**Duration:** 4 weeks
**Format:** Guided. You get resources each week, work on your own, and submit a final report for review.

## What is this project about?

Every few weeks the Reserve Bank of India (RBI) announces its interest rate decision, and traders across the country wait for it. But does the market actually move?

In this project you will test that on real Indian market data. You will measure how **Nifty 50** and **Bank Nifty** behave around RBI policy announcements, check whether the results are statistically meaningful or just noise, and finish by reading the policy statements themselves to see whether a more "hawkish" or "dovish" tone lines up with what the market does next.

You will learn how analysts ask a question, build a clean dataset, test it, and write up an honest conclusion, including when the answer is "no effect." **No finance knowledge is needed.**

## What you will learn

- Cleaning and analysing time series data with pandas
- Returns, volatility and the idea of "abnormal" returns
- Event study methodology
- Basic hypothesis testing (t-test, bootstrap)
- Simple text analysis (TF-IDF, or a pretrained model like FinBERT)
- Writing a short, honest research-style report

## Prerequisites

**Required**
- Basic Python (loops, functions, lists and dictionaries)
- Basic pandas and Matplotlib (or willingness to learn them in Week 1)
- School-level statistics: mean, standard deviation, a rough idea of a p-value

**Not required:** finance knowledge, machine learning, deep learning, prior NLP.

**Tools:** Python 3.9+, Jupyter or Google Colab, `pandas`, `numpy`, `matplotlib`, `yfinance`, `scipy`, `statsmodels`, `scikit-learn`

## 4-week roadmap

| Week | Focus | Deliverable |
|---|---|---|
| [Week 1](week1/) | **Learning week:** Python/pandas refresher, working with Nifty/Bank Nifty data, returns, plots | None. Just learn and follow along |
| Week 2 | Volatility, market model, abnormal returns, RBI policy dates | Table of abnormal returns around each announcement |
| Week 3 | Event study, t-test and bootstrap, cut vs hold vs hike | Results and plots with significance tests |
| Week 4 | Text tone (hawkish/dovish) and final report | Final report (4-6 pages) plus notebook/repo |

*Week 2 to 4 materials will be added to this repository as the project goes on.*

## Repository structure

```
reading-the-rbi-reading-the-market/
├── README.md              <- you are here
├── requirements.txt       <- Python packages
├── .gitignore
└── week1/
    ├── README.md          <- Week 1 overview (start here)
    ├── resources.md       <- what to read, in order
    ├── glossary.md        <- plain-language definitions
    ├── faq.md             <- common errors and fixes
    ├── announcement.md
    ├── week1_learning_notebook.ipynb  <- worked walkthrough, run it and experiment
    └── data/
        ├── README.md
        └── download_data.py <- backup data generator
```

## Final report format (Week 4)

1. Question and motivation (half a page)
2. Data and method
3. Results: plots, tables, significance tests
4. Discussion: what the results suggest and what they do not
5. Limitations
6. Conclusion

## Grading rubric

| Area | Weight |
|---|---|
| Data cleaning and correctness | 20% |
| Method and statistics done properly | 30% |
| Text-tone analysis | 15% |
| Quality of plots and clarity | 15% |
| Honest discussion of limitations | 20% |

Honest reasoning is rewarded over positive results. A clean "no significant effect" is a good outcome.

## Getting started

1. Open the [`week1/`](week1/) folder and read its `README.md`.
2. Follow the reading order in `resources.md`.
3. Open `week1_learning_notebook.ipynb` in Google Colab or Jupyter, run it cell by cell and experiment.
4. Week 1 has no assignment. The first deliverable is in Week 2.

## Academic honesty

You may use documentation, tutorials and AI tools to learn. The analysis, plots and written conclusions you submit must be your own work, and you should be able to explain every line.
