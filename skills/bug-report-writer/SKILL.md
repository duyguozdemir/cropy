---
name: bug-report-writer
description: Turn messy bug notes, chat messages, screenshots, logs or screen recordings into a clear, reproducible bug report ready for Jira, GitHub Issues, Linear or Azure DevOps. Use when the user says "write a bug report", "file this bug", "log an issue", pastes a crash log, or describes something broken in an app or website.
license: MIT
metadata:
  category: verify
  risk: read-only
  tags: "jira, github-issues, triage"
---

# Bug Report Writer

Convert raw observations into a bug report a developer can reproduce on the first try, without having to ask the reporter anything.

## Workflow

1. **Collect the raw input.** Read everything the user gave: notes, screenshots, logs, stack traces, video descriptions, Slack threads. Extract facts only; do not invent steps, versions or data.
2. **Find the gaps.** Check the input against the *Required fields* below. If a field that blocks reproduction is missing (steps, environment, actual result), ask for it in **one** short message listing all gaps together. If the user is not available or says "just write it", fill the gap with `⚠️ TBD: <what is needed>` instead of guessing.
3. **Classify.** Assign Severity and Priority using `references/severity-guide.md`. Severity = impact on the user/system. Priority = how soon to fix. They are independent; explain the choice in one line.
4. **Write the report** using the template below, in the target tracker's format (see *Output formats*).
5. **Self-check** with the checklist at the end before returning.

## Required fields

| Field | Why it matters |
|---|---|
| Title | Must be searchable and describe the symptom, not the guess |
| Environment | App version/build, OS + version, device/browser, account type, network, locale |
| Preconditions | State needed before step 1 (logged in, feature flag on, cart has 2 items…) |
| Steps to reproduce | Numbered, one action per step, exact data used |
| Expected result | What should happen, ideally with a source (spec, design, previous version) |
| Actual result | What happens, with exact error text copied verbatim |
| Reproducibility | Always / Intermittent (x of y tries) / Once |
| Evidence | Screenshot, video, logs, HAR, crash ID |

## Title formula

`[Area] <Symptom> when <Trigger> (<Condition>)`

- ✅ `[Checkout] "Pay" button stays disabled after entering valid card on iOS 18`
- ✅ `[Login] App crashes when tapping "Sign in with Apple" with no network`
- ❌ `Payment broken` (no symptom, no trigger)
- ❌ `Fix null pointer in PaymentViewModel` (a guessed cause, not a symptom)

## Template

```markdown
## Title
[Area] Symptom when Trigger (Condition)

**Severity:** S2 – Major   **Priority:** P1 – High
**Reproducibility:** Always (5/5)
**Regression:** Yes – works in v3.4.1, broken in v3.5.0 (or: Unknown)

### Environment
- App: v3.5.0 (build 1287), production
- Device / OS: iPhone 15, iOS 18.1
- Account: Free user, TR locale
- Network: Wi-Fi

### Preconditions
- User is logged in
- Cart contains 1 item

### Steps to Reproduce
1. Open the app and go to **Cart**
2. Tap **Checkout**
3. Enter card `4242 4242 4242 4242`, exp `12/30`, CVC `123`
4. Tap **Pay**

### Expected Result
Payment succeeds and the order confirmation screen opens.

### Actual Result
The button shows a spinner for ~2 s, then the toast "Something went wrong (E-402)" appears. No order is created.

### Evidence
- Screenshot: checkout_error.png
- Log excerpt:
  ```
  <paste only the relevant 5–20 lines>
  ```

### Notes (optional)
- Workaround: paying with Apple Pay works
- Not reproducible on Android 14 (Pixel 8)
```

## Output formats

- **GitHub Issues / Linear / GitLab:** Markdown as above.
- **Jira (wiki markup):** convert headings to `h3.`, bold to `*text*`, code to `{code}...{code}`, numbered lists to `#`. Put Severity/Priority in the fields, not only in the body, and say so.
- **Azure DevOps:** use "Repro Steps" and "System Info" sections.
- If the user does not name a tracker, use Markdown.

## Writing rules

- One bug per report. If the input contains several problems, write separate reports and list them at the top.
- Copy error messages and IDs verbatim, inside backticks.
- Use neutral, factual language. No blame ("the dev broke…"), no emotion ("terrible bug").
- Use real test data, never real customer PII. Mask emails, phone numbers, tokens and card numbers that look real (`j***@mail.com`, `Bearer ey…redacted`).
- Trim logs to the relevant lines; mention where the full log is.
- Put root-cause guesses only in *Notes*, clearly marked as a hypothesis.

## Self-check before returning

- [ ] Could a developer who has never seen the app reproduce it with only this report?
- [ ] Is every step a single action with concrete data?
- [ ] Are expected and actual results both present and different?
- [ ] Is the title a symptom + trigger, under ~100 characters?
- [ ] Are severity and priority justified?
- [ ] Is all sensitive data masked?

## Hand-off

After the report, offer one next step when it fits: "Want me to turn this into a regression test case?" (pairs with the `test-case-generator` skill) or "…an automated test?" (`test-automation-writer`).
