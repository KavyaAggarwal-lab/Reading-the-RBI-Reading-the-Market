# Week 2 Assignment: Abnormal Returns Around Every RBI Announcement

You will build a table with one row per RBI policy announcement and look at it descriptively. Significance testing comes in Week 3.

## Tasks

1. **Explore the dates.** Load `data/rbi_policy_dates.csv`. Report how many events there are, and how many are cuts, holds and hikes. Plot the repo rate over time.
2. **Write the function.** Turn the one-event worked example (Part D) into a function `event_study(date, returns)` that returns, for one announcement: the abnormal returns for days -5 to +5 for both Nifty 50 and Bank Nifty, the estimation-window sigma for both, and the volatility ratio for day 0.
3. **Build the full table.** Loop over all events and save the result as `abnormal_returns.csv` with one row per event. It must include at least:
   - event date, trading date, decision, change in bps, scheduled flag
   - AR for days -1, 0, +1, +2, +3 for both indices
   - CAR[0,+1] and CAR[0,+3] for both indices
   - sigma for both indices and the day 0 volatility ratio for Nifty
4. **Summarise by decision.** Show the average AR(0), CAR[0,+1] and CAR[0,+3] separately for cuts, holds and hikes, and how many events are in each group.
5. **Make two plots**, with titles and axis labels:
   - Average abnormal return by event day (-5 to +5), for Nifty and Bank Nifty
   - Average absolute return by event day (-5 to +5), to show volatility around the event
6. **Answer in text cells (2 to 4 sentences each):**
   - Why do we leave a gap between the estimation window and the event window?
   - Why do we use the market model for Bank Nifty but a constant mean for Nifty 50?
   - Which event had the largest absolute Nifty AR on day 0? Look it up. What was the decision, and was anything else happening around that time?
   - Name two reasons why the averages you computed might be misleading.

## Checklist before you finish

- [ ] Notebook runs top to bottom without errors (*Runtime > Restart and run all*)
- [ ] `abnormal_returns.csv` has one row per event (63 events if none was skipped, and any skipped event is explained)
- [ ] The estimation window uses only days before the event
- [ ] Both plots have titles, axis labels and legends
- [ ] The group sizes (cut, hold, hike) are shown next to the averages
- [ ] All written answers are in your own words
- [ ] The finished notebook is saved in your fork at `week2/week2_notebook.ipynb`, with its outputs visible

## What this is not

You are **not** asked to decide whether the effects are real. A small average abnormal return can be noise, and a large one can come from a few extreme days. Week 3 gives you the tools (t-test and bootstrap) to judge this properly. For now, describe what you see.
