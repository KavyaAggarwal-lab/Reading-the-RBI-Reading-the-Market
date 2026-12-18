# Week 2 Concepts, in Plain Language

## The big idea of an event study

We want to know whether an **event** (an RBI announcement) moved a market. The market moves a little every day anyway, so we cannot just look at the return on the event day. We must compare it with **what we would have expected that day if the event had not happened**.

```
abnormal return  =  actual return  -  expected (normal) return
```

If the abnormal return is large compared with how much the market usually wobbles, the event probably mattered. (Whether it is "large enough" is a statistics question for Week 3.)

## Windows

We use two windows of trading days, counted relative to the announcement day. Day 0 is the announcement day.

```
day:  -130 ......... -11 | -10 ... -1 | 0 | +1 +2 +3
      [ estimation window ]   gap      event  [ after ]
```

- **Estimation window (days -130 to -11, 120 days):** a "normal" period, used to learn what a typical day looks like.
- **Gap (days -10 to -1):** left out on purpose, so that any news or nervousness just before the event does not leak into our idea of "normal".
- **Event window (we look at days -5 to +5, and focus on -1 to +3):** where we measure abnormal returns.

Why day 0? The RBI announces its decision at about 10 a.m., while the market is open, so the reaction is included in the day 0 close-to-close return.

## Expected return: two simple models

**1. Constant-mean model (used for Nifty 50).** Expected return on any day = the average daily return in the estimation window. Nifty 50 *is* our market, so there is no other market to compare it with.

**2. Market model (used for Bank Nifty).** Bank Nifty moves with the broad market, so we first account for that:

```
BankNifty return  =  alpha  +  beta x Nifty return  +  noise
```

`alpha` and `beta` come from a straight-line fit (linear regression) on the estimation window. `beta` tells you how strongly Bank Nifty reacts to the market (beta = 1.2 means it moves about 20% more than Nifty). The expected Bank Nifty return on an event day is `alpha + beta x (Nifty return that day)`. What is left over is the part of the move that the broad market does not explain, which is more interesting for a banking-related event like a rate decision.

## Abnormal return (AR) and cumulative abnormal return (CAR)

- **AR on day t** = actual return - expected return, for that single day.
- **CAR over [a, b]** = the sum of the ARs from day a to day b. For example, CAR[0,+1] = AR(0) + AR(+1) shows the reaction over the announcement day and the day after.

We use simple (percentage) returns in this project, because adding them up over a few days is an accurate enough approximation.

## Volatility around the event

Volatility is how much returns jump around. One easy measure: the **size of the return** (absolute value). Compare:

```
volatility ratio = |return on day 0|  /  average |return| in the estimation window
```

A ratio above 1 means day 0 was bigger than a normal day. It does not tell you the direction.

## Why we also keep sigma

For each event we save **sigma**, the day-to-day standard deviation in the estimation window (for Bank Nifty, the standard deviation of the model's leftovers, called the residuals). Next week we compare an abnormal return with this "normal wobble" to decide whether it is unusually large.

## Things to be careful about

1. **Look-ahead:** the estimation window must only use days *before* the event. Never use returns from after the event to define "normal".
2. **Off-cycle events:** a few announcements (March 2020, May 2020, May 2022) were unscheduled. They are flagged in the data (`scheduled = 0`). Do not delete them, but keep an eye on them.
3. **Overlapping windows:** if two events are close together (for example March 27 and May 22, 2020), the estimation window of one can contain the event window of the other. We will list this as a limitation, not try to fix it.
4. **Other news on the same day:** RBI day is rarely quiet. Budget, global markets and earnings can all land near the same dates. We cannot remove this, so we must say it in the report.
5. **Few events:** we only have about 60 observations, and fewer in each group (cut, hike, hold). Be careful about big conclusions from small groups.
