---
name: bug-hunter
description: Read a code change (diff, branch, PR or files) as a tester and find likely bugs before manual testing starts, each with code evidence and steps to confirm it. Use when the user asks "find bugs in this PR", "what could break here?", "where should I test first?", or wants a pre-test bug scan. Not for writing up a bug that was already observed (use bug-report-writer) or for code style review.
license: MIT
metadata:
  category: verify
  risk: runs-code
  tags: "code-review, risk, pull-request"
---

# Bug Hunter

Find the bugs a tester would want to know about before opening the app. Every result is a **suspect**, not a confirmed bug, until someone reproduces it or a test run confirms it.

## Ground rules

- **Leave the project untouched.** Do not edit its code, change branches, post comments or create tickets unless the user asks. Test runs happen only in a temporary copy (step 6).
- **Evidence or nothing.** Every suspect points to a file and line and names the input or state that triggers it.
- **User-visible impact.** Report wrong behavior, lost data, crashes and security holes. Skip naming, formatting and refactoring ideas.
- **An empty result is valid.** Never add weak suspects to make the list look fuller.

## Workflow

1. **Set the scope.** Identify the change: a PR, a branch compared with its base, uncommitted work, or named files. If several are plausible, ask once. Record what was compared so the result can be repeated.
2. **Write down the promises.** From the story, spec, design or PR description, list what the change must do as short, checkable statements (`P1`, `P2`…). With no written requirement, derive promises from the existing behavior, tests and UI text, and mark them `inferred`.
3. **Read beyond the diff.** Open the changed functions in full, then their callers and the code that consumes their output. Many bugs sit in an unchanged caller that relied on the old behavior.
4. **Attack each promise.** Ask "which input, state or timing makes this false?" and use `references/bug-patterns.md` for the kinds of code that changed. Also look for promises that no code implements.
5. **Try to disprove each suspect.** Look for a guard, validation, type, framework guarantee or test that makes it impossible. Drop it if you find one. If the answer depends on something you cannot see (server config, another repo), keep it only as an open question.
6. **Confirm by running, when you can.** If the user agrees and the project can run locally, test each suspect in a temporary copy, never in the user's project. Use fake data and mocked services, so nothing reaches a real account or costs money. Include one control check that should pass, to prove the test setup works. Mark each suspect `Confirmed`, `Not reproduced` or `Not run`, and drop a suspect only when the run disproves it.
7. **Rank and report** using the format below.

## Confidence

| Level | Meaning |
|---|---|
| High | The full path from trigger to wrong result is visible in the code |
| Medium | The path is visible except for one stated assumption |
| Low | Do not list as a suspect; move it to *Open questions* |

Rate suggested severity S1–S4: S1 = core flow, money, data loss or security; S2 = important feature broken; S3 = minor wrong behavior; S4 = cosmetic. Sort by severity, then confidence.

## Output format

```markdown
## Bug hunt: <change name>
**Compared:** feature/promo-code against main (6 files)
**Result:** 1 suspect, 1 open question

| # | Suspect | Severity | Confidence | Run | Promise |
|---|---|---|---|---|---|
| 1 | Discount is applied twice when "Apply" is double-tapped | S1 | High | Not run | P2 |

### 1. Discount is applied twice when "Apply" is double-tapped
- **Where:** `src/cart/promo.ts:48`
- **Why:** `applyPromo()` subtracts from the current total, and the button stays enabled while the request is running.
- **Confirm it:**
  1. Add an item priced 100.00 to the cart
  2. Enter promo code `SAVE10`
  3. Double-tap **Apply** quickly
- **Expected:** total is 90.00
- **Likely actual:** total is 80.00

### Promise coverage
| Promise | Source | Status |
|---|---|---|
| P1: An expired code shows an error | AC-1 | No problem found |
| P2: A code can be used once per order | AC-2 | Suspect 1 |
| P3: The discount appears on the receipt | AC-3 | Not checked: receipt service is in another repo |

### Open questions
- Can a promo code be combined with a gift card? The spec does not say.

### Test first
1. Double-tap and retry on **Apply** (suspect 1)
2. Receipt total, because it could not be checked in code
```

## Self-check before returning

- [ ] Does every suspect have a location, a trigger and steps with concrete data?
- [ ] Did I try to disprove each one?
- [ ] Is a suspect called confirmed only if a run showed it, and is every other one worded as likely?
- [ ] Is existing behavior that this change did not cause labeled `pre-existing`?
- [ ] Did I say what I could not check? "No problem found" does not mean "works".
- [ ] Are secrets and personal data found in the code left out of the report?

## Hand-off

Once a suspect is reproduced, offer to file it with `bug-report-writer`. For promises with no tests, offer `test-case-generator`.
