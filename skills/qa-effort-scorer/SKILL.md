---
name: qa-effort-scorer
description: Estimate the QA effort of a story, bug fix or release as a time range and an XS–XL size, based on risk, number of checks and test configurations, with the calculation shown. Use when the user asks "how long will testing take?", "estimate QA effort", "size this ticket for QA", or needs testing numbers for sprint planning. Not for estimating development time.
license: MIT
metadata:
  category: plan
  risk: read-only
  tags: "estimation, sprint-planning, risk"
---

# QA Effort Scorer

Give an estimate the team can question and correct, not a number that appears from nowhere. Every total is built from countable work.

## Workflow

1. **Read the item.** Collect the requirement, affected areas, platforms and any code change. Do not start from a number suggested by the team; estimate first, then compare.
2. **Set the depth.** Score risk with the table below.
3. **Count the work.** List the checks, the configurations and the regression areas. Mark each count as `given` (stated in the source) or `assumed`.
4. **Calculate** with the formula. Use the team's own timings if they have them; otherwise use the defaults in `references/effort-baselines.md`.
5. **Set the confidence** and turn the total into a range.
6. **Report** the size, range, calculation, assumptions and what would change the estimate.

If the platforms or the main behavior are unknown, ask for them in **one** message. If the user wants a number anyway, state the assumption and use Low confidence.

## Risk sets the depth

Risk = **Impact** × **Likelihood**, each from 1 to 3.

| Score | Impact if it fails | Likelihood of a defect |
|---|---|---|
| 1 | Cosmetic or rarely used | Small, isolated change in well-tested code |
| 2 | Important feature, workaround exists | Several components, or limited test coverage |
| 3 | Money, data, security or a core flow | New integration, shared code or unclear requirements |

| Risk | Depth | What to count as checks |
|---|---|---|
| 1–2 | Light | Main flow and the most likely failure |
| 3–4 | Standard | Every rule, positive and negative, plus boundaries |
| 6–9 | Deep | Standard, plus state, interruption, recovery and access checks |

## Formula

```text
Design       = new checks × design minutes
Setup        = environment, accounts and test data
Execution    = (checks + extra configurations × checks repeated on each) × run minutes
Defect loop  = Execution × defect rate for the depth
Regression   = regression checks × regression minutes
Reporting    = fixed minutes

Expected     = sum of the lines above
```

- Do not multiply every check by every device. Run the full set on one main configuration and repeat only the checks that could behave differently on the others.
- The defect loop covers investigating, reporting and retesting. It does not cover the developer's fixing time.
- Waiting for a build, access or a third party is **not effort**. List it as a dependency.
- Estimate test automation on a separate line, only when it is in scope.

## Confidence and range

| Confidence | When | Range around Expected |
|---|---|---|
| High | Requirements are clear and most counts are given | −15% / +15% |
| Medium | Some counts are assumed | −20% / +40% |
| Low | Main behavior, platforms or scope are unclear | −25% / +100% |

## Size

| Size | Expected effort |
|---|---|
| XS | up to 1 h |
| S | over 1 h, up to 3 h |
| M | over 3 h, up to 6 h |
| L | over 6 h, up to 12 h |
| XL | over 12 h: suggest how to split it |

Sizes are not story points. If the team uses points, map sizes to points only with a mapping the team provides.

## Output format

```markdown
## QA effort: Promo code at checkout
**Size:** M   **Range:** 4.8–8.3 h (expected 6.0 h)   **Confidence:** Medium
**Risk:** Impact 3 × Likelihood 2 = 6 → Deep

| Work | Calculation | Minutes |
|---|---|---|
| Design | 14 checks × 5 | 70 |
| Setup | promo codes, 2 accounts | 30 |
| Execution | (14 + 2 extra configurations × 5) × 6 | 144 |
| Defect loop | 144 × 40% | 58 |
| Regression | 8 checks × 5 | 40 |
| Reporting | fixed | 15 |
| **Expected** | | **357** |

**Given:** iOS, Android and web; 4 acceptance criteria
**Assumed:** 14 checks; 5 of them repeated per extra platform
**Dependency:** sandbox payment account (not included in the hours)
**Would change the estimate:** combining codes with gift cards adds about 4 checks
```

## Rules

- Show the range first. Never give a single number as a promise.
- Do not lower an estimate to fit a deadline. Offer a smaller scope and name the risk that remains.
- For several items, estimate each one and count shared setup and regression only once.
- Use estimates to plan work, never to compare or rate people.

## Self-check before returning

- [ ] Do the lines add up, and does the size match the expected hours?
- [ ] Is every count marked as given or assumed?
- [ ] Are waiting time and automation kept out of the total?
- [ ] Did I name at least one thing that would change the estimate?

## Hand-off

Offer to write the counted checks with `test-case-generator`. If a code change is available and Likelihood is 3, offer a `bug-hunter` scan first.
