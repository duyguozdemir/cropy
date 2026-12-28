---
name: test-case-generator
description: Generate structured manual test cases (positive, negative, edge, boundary, security, accessibility) from a user story, PRD, acceptance criteria, Figma/screenshot, API spec or bug report, as a table, CSV for TestRail/Xray/Zephyr, or Gherkin (Given/When/Then). Use when the user asks for test cases, test scenarios, a test plan for a feature, or "what should I test?".
license: MIT
metadata:
  category: plan
  risk: writes-files
  tags: "test-design, gherkin, coverage, accessibility"
---

# Test Case Generator

Produce test cases that cover the requirement systematically, not just the happy path, in a format the user can paste into their test management tool.

## Workflow

1. **Understand the feature.** Read the source (story, PRD, screenshot, spec, bug). Summarize it back in 2–4 bullets: actors, inputs, outputs, business rules. List any rule that is ambiguous as an **Open question**. Do not silently invent business rules; if you must assume, write the assumption.
2. **Build a coverage map** before writing cases. Identify:
   - Every acceptance criterion → at least one positive and one negative case
   - Every input field → apply the techniques in `references/test-design-techniques.md` (equivalence partitioning, boundary values, decision tables, state transitions)
   - Cross-cutting checks from the *Risk checklist* below that apply
3. **Write the cases** in the requested format (default: table). Keep each case independent and atomic: one objective, one expected outcome per step that matters.
4. **Prioritize** each case: `High` = core flow / money / data / security, `Medium` = important alternative flows, `Low` = cosmetic or rare.
5. **Return** the summary, the open questions, the cases, and a one-line traceability note (which criterion each case covers).

## Case anatomy

| Field | Rule |
|---|---|
| ID | `TC-<AREA>-<NNN>`, e.g. `TC-LOGIN-001` |
| Title | Starts with a verb: "Verify user can…", "Verify error when…" |
| Type | Positive / Negative / Boundary / Edge / Security / A11y / UI / Performance |
| Priority | High / Medium / Low |
| Preconditions | State and test data needed |
| Steps | Numbered, one action each |
| Test data | Concrete values (`email: qa+1@example.com`), not "valid email" |
| Expected result | Observable and verifiable; quote exact messages if known |
| Covers | Acceptance criterion ID or rule |

## Output formats

**Table (default)**: one Markdown table, columns as in *Case anatomy*. For long suites, group by area with a heading per group.

**CSV**: same columns, steps joined with `\n` inside quotes, ready for TestRail / Xray / Zephyr import. Save as a `.csv` file when tools allow.

**Gherkin**: one `Feature`, `Background` for shared preconditions, `Scenario Outline` + `Examples` for data-driven cases, tags for type and priority:

```gherkin
Feature: Login with email

  Background:
    Given the user is on the login screen

  @positive @high
  Scenario: Successful login with valid credentials
    When the user enters "qa+1@example.com" and "Valid#123"
    And taps "Sign in"
    Then the home screen is displayed

  @negative @high
  Scenario Outline: Login is rejected with invalid input
    When the user enters "<email>" and "<password>"
    And taps "Sign in"
    Then the error "<message>" is shown

    Examples:
      | email             | password  | message                       |
      | qa+1@example.com  | wrong     | Email or password is incorrect |
      | not-an-email      | Valid#123 | Enter a valid email            |
      |                   | Valid#123 | Email is required              |
```

## Risk checklist (include what applies)

- **Input:** empty, whitespace only, max length, max+1, special chars, emoji, RTL text, leading/trailing spaces, copy-paste
- **State:** first-time user, returning user, logged out mid-flow, session expired, app killed and reopened, back button / swipe back, double tap on submit
- **Data:** zero, one, many items; very long names; duplicates; deleted/archived references
- **Network:** offline, slow 3G, request timeout, server 4xx/5xx, retry after failure
- **Platform (mobile):** permissions denied/revoked, background → foreground, rotation, small screen, dark mode, font scaling, low battery mode, OS version min/max
- **Platform (web):** supported browsers, responsive breakpoints, refresh, multiple tabs, browser autofill
- **Localization:** long translations, date/number/currency formats, timezone boundaries
- **Security:** unauthorized access via URL/deep link, other user's IDs, injection in text fields, sensitive data in logs/screens
- **Accessibility:** screen reader labels, focus order, contrast, touch target size
- **Money / subscriptions:** purchase, cancel, restore, refund, trial expiry, price display per region

## Quality bar

- Positive : Negative ratio roughly 1 : 1 or more negatives for input-heavy features.
- No duplicate cases that differ only in wording; merge them into a Scenario Outline or data table.
- Expected results are never "works correctly" or "as expected": say what is seen.
- Keep cases tool-agnostic unless the user named a tool.

## Hand-off

Offer to automate the High priority cases with the `test-automation-writer` skill, or to file any discovered spec gaps with `bug-report-writer`.
