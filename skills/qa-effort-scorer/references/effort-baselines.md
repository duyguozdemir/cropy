# Effort Baselines

These defaults are starting points, **not industry benchmarks**. Replace them with the team's own numbers as soon as possible, and say in the estimate which ones were used.

## Default timings

| Work | Simple | Typical | Complex |
|---|---|---|---|
| Design, minutes per new check | 3 | 5 | 10 |
| Run, minutes per check | 3 | 6 | 15 |
| Regression, minutes per check | 3 | 5 | 10 |
| Setup, minutes in total | 10 | 30 | 90 |
| Reporting, minutes in total | 10 | 15 | 30 |

- **Simple:** one screen or request, no special data.
- **Typical:** a short flow with prepared test data.
- **Complex:** several systems, roles or devices, or waiting for a state change.

If checks differ a lot, split them into groups and calculate each group separately.

## Defect rate

| Depth | Share of execution time |
|---|---|
| Light | 10% |
| Standard | 25% |
| Deep | 40% |

Go one level higher when the area had many recent bugs or the requirements are still changing.

## Counting configurations

A configuration is a combination that can change the result: platform, OS version, browser, role, plan or locale.

1. Choose the most used configuration as the main one and run all checks there.
2. For every other configuration, ask what could behave differently.
3. Repeat only those checks. Count zero if nothing could differ, and say so.

## Often forgotten

- Creating accounts, purchases or subscriptions in a specific state
- Upgrading from the previous app version
- Checking analytics, emails and push notifications
- Accessibility and localization checks
- A smoke test after release

## Calibrating with real data

After the work is done, record the expected and actual hours for each item.

1. Wait until there are at least 5 finished items of a similar kind.
2. Calculate `actual ÷ expected` for each one and take the median.
3. Multiply the default timings by that median.
4. Repeat from time to time, and look at large misses individually. A miss caused by a scope change should not affect the timings.

Example: ratios of 0.9, 1.1, 1.2, 1.3 and 2.0 have a median of 1.2, so a 5-minute check becomes 6 minutes.
