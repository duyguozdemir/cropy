# Framework Notes & Examples

Same scenario in each framework: *A registered user logs in and sees their name on the home screen; a wrong password shows an error.*

---

## Playwright (TypeScript) — web

```ts
// tests/login.spec.ts
import { test, expect } from '@playwright/test';

const USER = { email: process.env.TEST_USER_EMAIL!, password: process.env.TEST_USER_PASSWORD! };

test.describe('Login', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
  });

  test('user can log in with valid credentials @smoke', async ({ page }) => {
    await page.getByLabel('Email').fill(USER.email);
    await page.getByLabel('Password').fill(USER.password);
    await page.getByRole('button', { name: 'Sign in' }).click();

    await expect(page).toHaveURL(/\/home/);
    await expect(page.getByRole('heading', { name: /welcome/i })).toBeVisible();
  });

  test('wrong password shows an error', async ({ page }) => {
    await page.getByLabel('Email').fill(USER.email);
    await page.getByLabel('Password').fill('wrong-password');
    await page.getByRole('button', { name: 'Sign in' }).click();

    await expect(page.getByRole('alert')).toHaveText('Email or password is incorrect');
    await expect(page).toHaveURL(/\/login/);
  });
});
```
Run: `npx playwright test tests/login.spec.ts`

Tips: use `getByRole`/`getByLabel`/`getByTestId`; web-first assertions (`await expect(...)`) auto-wait; log in once via `storageState` in a setup project for suites that need an authenticated user; mock third parties with `page.route`.

---

## Maestro — iOS & Android

```yaml
# .maestro/login.yaml
appId: com.example.app
tags:
  - smoke
env:
  EMAIL: ${TEST_USER_EMAIL}
  PASSWORD: ${TEST_USER_PASSWORD}
---
- launchApp:
    clearState: true
- tapOn:
    id: "login_email"
- inputText: ${EMAIL}
- tapOn:
    id: "login_password"
- inputText: ${PASSWORD}
- tapOn: "Sign in"
- assertVisible:
    text: "Welcome.*"
```
Run: `maestro test .maestro/login.yaml -e TEST_USER_EMAIL=... -e TEST_USER_PASSWORD=...`

Tips: prefer `id:` (accessibilityIdentifier / resource-id) over text for localized apps; `clearState: true` for independence; put shared steps in a sub-flow and call with `runFlow`; use `extendedWaitUntil` instead of fixed waits.

---

## Appium + WebdriverIO (TypeScript) — mobile

```ts
// test/specs/login.e2e.ts
describe('Login', () => {
  it('user can log in with valid credentials', async () => {
    await $('~login_email').setValue(process.env.TEST_USER_EMAIL!);
    await $('~login_password').setValue(process.env.TEST_USER_PASSWORD!);
    await $('~login_submit').click();

    const greeting = await $('~home_greeting');
    await expect(greeting).toBeDisplayed();
    await expect(greeting).toHaveText(expect.stringContaining('Welcome'));
  });
});
```
Run: `npx wdio run wdio.conf.ts --spec test/specs/login.e2e.ts`

Tips: `~id` = accessibility id (works on both platforms); avoid XPath; reset app state via capabilities (`appium:noReset: false`) or a deep link.

---

## Cypress — web

```ts
describe('Login', () => {
  it('wrong password shows an error', () => {
    cy.visit('/login');
    cy.findByLabelText('Email').type(Cypress.env('TEST_USER_EMAIL'));
    cy.findByLabelText('Password').type('wrong-password', { log: false });
    cy.findByRole('button', { name: 'Sign in' }).click();
    cy.findByRole('alert').should('have.text', 'Email or password is incorrect');
  });
});
```
Tips: needs `@testing-library/cypress` for `findBy*`, otherwise `cy.get('[data-testid=...]')`; use `cy.session` for login caching; `cy.intercept` for network control.

---

## API test — Playwright `request`

```ts
import { test, expect } from '@playwright/test';

test('POST /login rejects wrong password', async ({ request }) => {
  const res = await request.post('/api/login', {
    data: { email: process.env.TEST_USER_EMAIL, password: 'wrong' },
  });
  expect(res.status()).toBe(401);
  expect(await res.json()).toMatchObject({ error: 'INVALID_CREDENTIALS' });
});
```
Tips: assert status, schema/shape and key fields; create data through the API in `beforeEach` and clean it up after.

---

## Native: XCUITest / Espresso (short)

- **XCUITest (Swift):** `app.textFields["login_email"].tap(); app.textFields["login_email"].typeText(email)`; assert with `XCTAssertTrue(app.staticTexts["home_greeting"].waitForExistence(timeout: 5))`.
- **Espresso (Kotlin):** `onView(withId(R.id.login_email)).perform(typeText(email), closeSoftKeyboard())`; assert with `onView(withId(R.id.home_greeting)).check(matches(isDisplayed()))`; use Idling Resources instead of sleeps.
