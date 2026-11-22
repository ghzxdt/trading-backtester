# Review page v2: profit, edges and the information for a thesis

Spec, 2026-11-21. The user approved sending it to the research chat as the Review page spec ("Yes, send it",
2026-11-21). Written in the backtester chat. The research chat owns the page (`thesis/review.py`,
`thesis/review_template.html`, built 2026-11-19) and decides how to build it. Nothing here asks the research app to
change a registered rule, a stance version or its CLAUDE.md.

## What the page is for

The user named three aims: profit, finding edges, and being shown the information to establish a thesis. They are
one loop, not three sections. Information builds the thesis. The thesis becomes a plan with levels, the plan
becomes a trade, and the trade's result becomes evidence. The evidence then decides which information deserves
space next time. The page runs that loop every day and keeps score.

One rule makes the combination work: **tested evidence outranks information.** Every item on the page has a tag
saying how far it has been tested. Only a tested edge can trigger or size a trade. Context can shape the thesis,
but it is never the reason for a trade.

| Tag | Meaning | Source | What it may do |
|---|---|---|---|
| Tested edge | A Lead (Lead v3) | trade_simulation.json, evidence cards | trigger and size a trade |
| Tested, no effect | A registered filter test found no difference for this rule | filter_tests.json | nothing; the page says so |
| Unresolved | A registered test leaned one way but did not pass (q of 0.10 or more, or 1993-2009 disagrees) | filter_tests.json | a caution, never a rule |
| Untested | Everything else (news, macro, untested levels; "too few trades" counts here) | none | narrative only; one click sends it to the idea ledger |

## What v1 already does (keep)

- Callouts marked act, watch or info, each naming its source.
- Setups that fired or are within 3%, and the plan: entry, exit rule, and "set a loss limit".
- Callouts for events, earnings, VIX, and a weekend or holiday before the next open.
- Levels for charts.
- Verdict changes, the forward record, a summary of the filter tests, System status problems and the evidence's
  age.
- The paper ticket, calls by relation, missed closes, the research queue with months to each Lead's forward check,
  and the two undecided items.
- The backtester's files are optional reads, and the Daily thesis is one click away.

All of that stays.

## Example: what v2 would have shown after the Nov 20 close

Real numbers: data to the 2026-11-20 close, backtester run of 2026-11-21, development window 2010-01-01 to
2026-11-13.

```
ACT    QQQ closed at 608.45 on Nov 20 (-5.7%). Bollinger and RSI(14) fired; both are Leads at the next open.
       They fire in the same sell-offs: one bet, one size. Entry: Monday Nov 23 at the open.
       Exit: a close above 642.49 on Monday (5-day-average exit, recomputed each day). Time stop: Dec 7.
       Bollinger, next open, 104 trades since 2010: mean +0.79%, median +1.13%, 10th percentile -1.27%,
       worst -15.1%; 13 went more than 5% against before exiting. TQQQ version: worst -47.6%.
       RSI(14), next open, 26 trades: mean +2.81%, worst -1.63%, worst point inside a trade -11.6%.
       Size: set a loss limit.
WATCH  Rule trade, not a stance: RSI(2) at the close, in since Nov 17 at 656.95, now -7.4% (low -7.7%).
       10 of its 192 trades since 2010 went that far against; 1 of those 10 finished positive.
       Exit: a close above 642.49. Time stop: Dec 2.
WATCH  In the holding window: Thanksgiving (closed Nov 26, half day Nov 27) and the jobs report on Dec 4.
       A release within 5 sessions: tested on both rules, no difference shown.
WATCH  VIX 35.9, above VIX3M (30.9): moves run larger, which matters for size. For taking or skipping the
       setup: VIX 20+ and VIX above VIX3M showed no difference for Bollinger; too few RSI(14) trades to test.
INFO   If Monday opens 0.5% or more higher: unresolved. After such gaps, Bollinger trades did 1.3% worse and
       RSI(14) trades 2.7% worse since 2010 (q 0.11), but 1993-2009 did not show it.
EDGE   RSI(14) beats trades started at the same VIX level (+2.5% a trade, q 0.002). Bollinger (+0.5%) and
       RSI(2) (+0.3%) are not shown beyond that (q 0.11).
```

v1 shows most of this, with six differences:

- It gives the exit level as "about $646.34" (today's 5-day average). The close that actually exits is any close
  above $642.49.
- It looks for events only 5 business days out. The 5-day-average exit can hold 10 sessions.
- It calls VIX "a stress reading" without saying that VIX was tested on these rules and made no difference.
- It lists two plans for what is one bet.
- It shows no spread and no worst case.
- It shows nothing about the RSI(2) rule trade. That trade is in the market but is not a stance.

## Changes, in order

### Step 1. Fix what v1 shows (small)

1. **Show the close that exits.** The rule is "first close above the 5-day average", and that average includes the
   exit day's close. So tomorrow's exit is any close above the mean of the last 4 closes: x > (sum of 4 + x) / 5
   means x > (sum of 4) / 4. Show that price, not today's 5-day average. Test: a fixture where the two differ.
2. **Use the holding window, counted in exchange sessions.** Check events, earnings and holidays from the entry to
   the rule's time stop: 10 sessions after the signal for the 5-day-average exit, 5 for hold_5. Show the time-stop
   date. Count sessions on the exchange calendar. `_sessions_ahead` uses business days, so it counts Thanksgiving
   as a session: for a Nov 20 signal, the 5th session is Nov 30, not Nov 27.
3. **Tag the context callouts** with the result of the registered filter test for the rule in play:

   | Context | Filter test |
   |---|---|
   | VIX level | `vix_level` |
   | VIX above VIX3M | `vix_term_structure` |
   | SPY below its 200-day average | `spy_200d_trend` |
   | A release within 5 sessions | `release_within_5_sessions` |
   | A gap up at the open | `gap_at_next_open` |

   Wording, from the test's label:
   - "No meaningful difference", or "Insufficient evidence" with p of 0.10 or more: "tested on this rule, no
     difference shown".
   - p below 0.10 but q of 0.10 or more, or 1993-2009 pointing the other way: "unresolved".
   - "Too few trades": "untested (too few trades)".

   VIX stays a watch callout, because larger moves matter for size. It is no longer worded as a reason to take or
   skip a setup.
4. **One bet.** When several Leads fire on the same ETF at the same close (Bollinger and RSI(14) on Nov 20), show
   one plan with one size and list the rules under it. Show each rule's exit only where they differ.

### Step 2. The trade (profit)

5. **Show the spread on the plan**, from the evidence cards:
   - trades, mean, median and 10th percentile
   - the worst trade, and the worst point inside a trade (MAE)
   - how many trades went more than 5% against before exiting
   - the TQQQ version's worst trade

   An average alone hides the risk that should size the trade.
6. **Show open rule trades for every Lead.** This includes close-only Leads (the RSI(2) trade since Nov 17).
   - Label each one "rule trade, not a stance", with the next exit close and the time stop.
   - For every open trade, the rule's or yours, show how far it has gone against you compared with the rule's
     history. Use the right comparison group: past trades of the same rule whose worst point reached the same
     drawdown, how many of them finished positive, and n.
   - Don't compare a drawdown so far with the whole-trade MAE of all trades unless the page says that is what it
     shows.
   - Source: the backtester's trade list, `exports/trades/<run>.csv`, named in trade_simulation.json `trade_list`.
     Its columns include `mae`, `net` and `sessions`. Read it as optional, like the other backtester files.
7. **Size the trade once a loss limit is set** (`risk.max_loss_per_trade`). Size = the limit divided by the
   distance to the trade's "wrong if" level. Beside it, show the size at which the rule's worst past drawdown would
   cost the full limit, at 1x and in TQQQ (from the leveraged version's MAE). Until a limit is set, keep "set a loss
   limit".
8. **Show what to expect over a year**, per Lead:

   | Lead | Trades a year | Mean per trade |
   |---|---|---|
   | RSI(2), at the close | about 11.4 | +0.59% |
   | Bollinger | about 6.2 | +0.79% (next open) to +0.84% (close) |
   | RSI(14) | about 1.5 | +2.8% to +3.1% |

   Show beside it:
   - The time in the market: 2% to 17% of days.
   - The benchmark result, reproduced in the backtester: at the same total volatility, QQQ held beat every Lead's
     yearly return in 2010-2026. For example, QQQ Bollinger at the next open made +4.77% a year against +9.17% for
     QQQ held at that same volatility.
   - What follows: the profit case is the expected result per trade, as an add-on to a held position, an overlay,
     or TQQQ during the trade. It does not replace holding.

   Put this in the weekly mode, one click from the plan.

### Step 3. The thesis (information in the order a view is built)

9. **Add a thesis section** after the plan:
   - **Regime, in two lines:** trend (SPY and QQQ against their 200-day averages), volatility (VIX, and VIX
     against VIX3M), breadth (RSP against SPY) and credit. Each item is tagged.
   - **Where price sits against the levels that matter:** trigger closes, the exit close, the lower band, the 5-,
     20-, 50- and 200-day averages, and the prior swing high and low. v1 has most of these; add the 20-day average,
     the swing points, and a copyable list of the levels for chart alerts.
   - **Catalysts inside the holding window:** releases, mega-cap earnings, holidays and half days.
   - **Analogs:** the last 5 to 10 times the setup fired, from the trade list. Show each signal date, so the user
     can look it up on the chart, with that trade's result and worst point.
   - **What would change the call**, as on the Daily thesis.
10. **Pre-fill a structured thesis from the plan** and save it as a call. Calls schema 2 already has exit levels,
    opportunity ids, "leans on" tags and a relation, so no new store is needed. The thesis records:
    - instrument, direction, entry, exit and horizon
    - the "wrong if" level
    - what it leans on (rule ids and context items, each with its tag)
    - its relation to the rule: take, veto or override

    Optional, later: a stated confidence (50 to 90%). After about 50 scored theses, the page can show whether
    stated confidence matched results.

### Step 4. Edges (which are real, and whether they are holding)

11. **Show edge health per Lead:**
    - the development excess, with its 90% interval
    - the 1993-2009 result
    - the forward record against its band, plus open rule trades that will join it
    - the same-volatility test. RSI(14) beats trades started at the same VIX level (+2.5% a trade, q 0.002).
      Bollinger (+0.5%) and RSI(2) (+0.3%) are not shown beyond it (q 0.11).

    The same-volatility result is the most important fact on the page about how good each edge is.
12. **Compare your record with the rules**, by opportunity id:
    - what the rule did against what you did (take, veto, override, missed)
    - results by "leans on" tag (tested against untested context)
    - process: whether the exit level was recorded before entry, and whether you acted per the plan

    Below about 20 scored items in a group, say "too few to judge".
13. **Extend the research queue.** Keep v1's ideas and forward checks. Add the tests that are due and what each
    waits for:
    - IWM's first 1993-2009 look: the backtester's next registered study run.
    - The credit filter: not registered yet.
    - Opening-range tests: when the minute history reaches the registered minimum.
    - The gap filter: its forward count.

### Step 5. Timing

14. **Add three modes:**
    - **Pre-close** (3:30 to 3:50 PM ET), from the live minute bars: the estimated close against the trigger levels
      of the close-entry Leads. Watch only; no stance change.
    - **Evening:** as now.
    - **Saturday weekly review**, after the weekly run: edge health, the forward record, the scoreboard and the
      queue open; today's sections folded.

    Why pre-close matters:
    - 4 of the 6 Leads enter at the close. Most are also Leads at the next open with similar results.
    - RSI(2), the most frequent at about 11 trades a year, is a Lead only at the close.
    - On Nov 20, three close-entry Leads fired. They could only be taken before the bell.

    Whether a stance should ever take a close entry is a separate, versioned decision for the user. The pre-close
    view only informs.
15. **Scale "near a trigger" to volatility.** "Within 3%" is less than one day's move with VIX at 36, and several
    days' moves in a calm market. Use a multiple of ATR(14), for example 1.5x, and show the % beside it.

## Statistical guardrails (all steps)

- Every number shows its n, plus an interval where one exists. Small samples are labelled as small.
- No composite score, and no probability of profit computed by the app.
- Agreeing context is not added up: five items pointing the same way are not five pieces of evidence.
- The forward band can flag a break, but it can't confirm an edge. That would take years at these trading rates.
- Context tags come only from registered filter tests, and an "Unresolved" result never changes a rule. A filter
  worth using becomes a new registered strategy version in the backtester.
- Statistics come from the backtester's files, the one source of truth. The research app doesn't recompute edge
  statistics.

## Architecture

- The page stays a read model, built in `thesis/review.py` from the Daily thesis state and the backtester's optional
  files. Add the trade list CSV and the evidence cards wherever they aren't read already.
- No new collection and no new log. Calls stay the one place a thesis is written.
- Deterministic: the same inputs give the same page. Each step gets fixture tests: the exit close, the holding
  window in exchange sessions, the tag mapping, the one-bet grouping, the drawdown comparison group, and the sizing
  arithmetic.
- A small mapping table links each context item to its filter test id, so a newly registered filter test shows up
  as a tag without code changes anywhere else.
- Trigger levels stay computed by the research app at each build: they move daily, and the backtester runs weekly.
  If it isn't covered already, add a test that the research app's signal days match the backtester's `signal_days`
  export.
- Review stays the front page. The Daily thesis is its detail page ("show me the evidence").

## Leave out

- Raw news lists.
- Every macro series.
- Tickers the user doesn't trade.
- Untested indicators shown as signals.
- Composite scores.
- Kalshi and perpetuals (already removed).

## Needs from the user (unchanged)

- A maximum loss per trade.
- Whether QQQ trades add to a held position or stand alone.

The page assumes neither.

## Backtester side (only if needed later)

The forward record counts a trade only once it exits, so open rule trades don't appear in trade_simulation.json.
If the research app's own copy of the exit rules isn't enough for item 6, the backtester can add open trades to its
export. That is an added field; existing fields keep their names.
