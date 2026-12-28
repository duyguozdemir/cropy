---
name: test-automation-writer
description: Convert manual test cases, Gherkin scenarios, bug reproduction steps or a described user flow into maintainable automated tests for Playwright (web, TS/JS/Python), Maestro (mobile YAML), Appium/WebdriverIO, Cypress, XCUITest, Espresso or REST API tests. Use when the user asks to automate a test, write an E2E/UI/API test, convert a test case to code, or fix a flaky test.
license: MIT
metadata:
  category: automate
  risk: runs-code
  tags: "playwright, cypress, maestro, appium, api"
---

# Test Automation Writer

Write automated tests that are readable, stable and easy to maintain, following the conventions of the chosen framework.

## Workflow

1. **Pick the framework.** Use what the user names or what their repo already uses (look for `playwright.config.*`, `cypress.config.*`, `.maestro/`, `wdio.conf.*`, `*.xcodeproj` UI test targets, `androidTest/`). If nothing is known, ask once; default suggestion: **Playwright + TypeScript** for web, **Maestro** for mobile, **Playwright `request`** or the repo's HTTP client for API.
2. **Read the source scenario** (test case, Gherkin, bug report, flow description). List the steps, the test data and the assertions. If an expected result is vague, ask or write a clearly marked `TODO` assertion; never assert something you made up.
3. **Find selectors.** Use, in this order: accessibility role + name → test IDs (`data-testid`, `accessibilityIdentifier`, `resource-id`) → visible text → stable attributes. Never use generated class names, deep CSS chains or absolute XPath. If test IDs are missing, list the ones the dev team should add.
4. **Write the test** following the *Rules* below and the framework notes in `references/frameworks.md`.
5. **Explain how to run it** (one command) and list any setup it assumes (env vars, test account, seed data).
6. If code execution is available and the project is present, run the test and fix failures before returning.

## Rules

- **One behavior per test**; test name says the behavior: `user can checkout with saved card`.
- **Arrange / Act / Assert** structure, visible in the code.
- **No hard waits** (`sleep`, `waitForTimeout`, `Thread.sleep`). Rely on auto-waiting or wait for a specific condition.
- **Assert outcomes users see** (text, URL, element state), plus API/DB state when relevant. Every test has at least one meaningful assertion.
- **Independent tests**: each test sets up its own data (API call, fixture, seed) and can run alone and in parallel. No order dependency.
- **No secrets in code**: read credentials and base URLs from env vars / config. Use test accounts.
- **Page Object / Screen Object** (or Playwright fixtures) only when a screen is used by 2+ tests; keep simple tests flat.
- **Data-driven** cases (Scenario Outline / tables) become parameterized tests, not copy-paste.
- **Tags** for priority/suite (`@smoke`, `@regression`) when the framework supports them.
- Keep comments for *why*, not *what*.

## Fixing flaky tests

When asked to fix a flaky test, check in this order and say which one it was:
1. Hard waits or racing on animations → replace with condition waits
2. Brittle selectors → switch to role/test ID
3. Shared state between tests (same user, leftover data) → isolate data
4. Assertions on data that changes (dates, counts, ordering) → control or relax the data
5. Environment/network → mock or stub the unstable dependency
Do not "fix" flakiness by only adding retries or longer timeouts.

## Output

- The test file(s) in a code block or as files, with the path they belong to.
- A short "Run it" section with the command.
- "Assumptions" and "Selectors the app should add" sections if any.

## Hand-off

If the test fails against the app for a real reason, offer to write it up with the `bug-report-writer` skill.
