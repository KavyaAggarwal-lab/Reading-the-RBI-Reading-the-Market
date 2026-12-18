# Week 2: Abnormal Returns Around RBI Announcements

## Goal of the week

Last week you learned to handle prices and returns. This week you answer the first real question of the project:

> On an RBI policy day, did Nifty 50 and Bank Nifty move by more than they normally would?

To do that you will learn what "normal" means, measure what is **abnormal**, and build a table with one row per RBI announcement. This table is the raw material for the tests in Week 3.

## What you will learn

- Realised volatility and why it matters for an event study
- The **market model** and the idea of an expected return
- Abnormal returns (AR) and cumulative abnormal returns (CAR)
- Estimation windows and event windows
- Turning a one-event calculation into a function and a loop over all events
- Reading an event-study table honestly

## Time needed

About **6 to 8 hours** over the week.

| Step | What to do | Rough time |
|---|---|---|
| 1 | Read this page and `concepts.md` | 40 min |
| 2 | Read the resources in `resources.md` | 1.5 to 2 hrs |
| 3 | Run Part A to D of `week2_notebook.ipynb` (worked example) | 1.5 hrs |
| 4 | Do Part E: write the function, build the full table | 2 to 3 hrs |
| 5 | Plots, written answers, save to your fork | 1 hr |

## Order of work

1. Read `concepts.md` first. It is short and explains every term.
2. Go through `resources.md` in the order given.
3. Open `week2_notebook.ipynb` from your fork in Colab and run it from the top. Parts A to D are fully worked for **one** event.
4. Complete the **TODO** cells in Part E for **all** events.
5. Check `faq.md` before asking for help.
6. Save your finished notebook in your fork, as described in `submission_guidelines.md`.

## Deliverable

Your completed `week2_notebook.ipynb`, saved in your own fork of the repo. It should:

1. Run top to bottom without errors
2. Build the table with one row per RBI announcement
3. Contain your written answers

See `assignment.md` for the exact task and checklist.

## Files in this folder

- `concepts.md`: every idea of the week in plain language
- `resources.md`: what to read, in order
- `assignment.md`: the task and checklist
- `faq.md`: common problems and fixes
- `submission_guidelines.md`: how to save your work in your fork
- `announcement.md`: Week 2 message
- `week2_notebook.ipynb`: worked example plus your task
- `data/rbi_policy_dates.csv`: the list of RBI policy announcements (see `data/README.md`)
