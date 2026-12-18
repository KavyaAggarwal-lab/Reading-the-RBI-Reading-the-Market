# RBI Policy Dates

`rbi_policy_dates.csv` lists every RBI Monetary Policy Committee (MPC) **rate decision** from the first MPC meeting (4 October 2016) to the 4 December 2026 decision.

## Columns

| Column | Meaning |
|---|---|
| `event_no` | Running number, 1 to 63 |
| `date` | The day the decision was **announced** (the last day of the meeting) |
| `decision` | `cut`, `hold` or `hike` for the policy repo rate |
| `change_bps` | Change in the repo rate in basis points (100 bps = 1 percentage point) |
| `repo_rate_after` | Repo rate (%) after that decision |
| `scheduled` | 1 for a pre-announced meeting, 0 for an unscheduled (off-cycle) meeting |

## Counts

63 events: 13 cuts, 40 holds, 10 hikes. Three events are off-cycle: 27 March 2020, 22 May 2020 and 4 May 2022.

## What is not included

- Policy announcements **before** October 2016. The MPC did not exist, and the decision process was different.
- A special MPC meeting on 3 November 2022. It was a meeting about a report to the government and had no rate decision.
- Decisions on liquidity measures only (such as changes to the cash reserve ratio) when the repo rate stayed the same. These are counted as `hold`.
- Changes in the policy **stance** (for example "neutral" to "calibrated tightening"). The stance matters for the market too, and we will come back to it in Week 4 when we read the statements.

## Sources and checking

Compiled from the RBI's MPC resolutions and published tables of MPC decisions (RBI, NIPFP working paper on MPC decisions, and RBI's monetary policy pages). The repo-rate path was cross-checked against published rate histories, and the number of meetings matches the RBI's count (the December 2026 meeting is its 64th, including the special November 2022 meeting).

Please do **spot-check a few dates** against https://www.rbi.org.in/scripts/annualpolicy.aspx. If you find a mistake, tell your mentor so the file can be corrected for everyone.

## A note on the latest events

The 4 December 2026 decision was a 50 bps hike to 6.00%. The pre-meeting poll expectation was a smaller (25 bps) hike. Keep this in mind: a decision that differs from what the market expected may matter more than the decision itself. We will return to this idea in Week 3.
