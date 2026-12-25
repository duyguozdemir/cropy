# Bug Patterns

Use only the sections that match the changed code. These are questions to ask, not findings. A pattern becomes a suspect only when the code shows a real path to a wrong result.

## Conditions and values

- Is a boundary off by one (`<` vs `<=`, first or last item, last page)?
- Are `0`, `false` and an empty string treated as "missing"?
- Does a new enum value or status fall into a wrong default branch?
- Is money calculated with floats, or rounded at different steps in different places?

## State and timing

- What happens on a double tap, or when the user leaves before the response arrives?
- Can an older response overwrite a newer one (search, filters, tabs)?
- Is state left over after logout, an account switch or a failed attempt?
- Is a loading flag cleared on every path, including errors?

## Data and storage

- Do existing records work with the new field, or is it assumed to be present?
- Is the cache refreshed after create, update and delete?
- If step 2 of a multi-step write fails, what remains from step 1?
- Can a retry create a duplicate?

## API and integration

- Did a field name, type or nullability change on only one side?
- Can an older app version still talk to the new backend?
- Are timeouts, 401, 429 and 5xx handled differently from "no data"?
- Do pagination, sorting and filtering still work together?

## Access and security

- Is permission checked on the server, or only hidden in the UI?
- Can changing an ID in the request expose another user's data?
- Does user input reach a query, HTML, a file path or a redirect without protection?
- Are tokens or personal data written to logs or analytics?

## Dates and localization

- Are time zones, daylight saving and month ends handled?
- Is text compared or sorted without considering locale (for example Turkish `i` / `İ`)?
- Is a translation missing, or is a number parsed with the wrong decimal separator?

## Mobile and web lifecycle

- Does the flow survive background and foreground, rotation, refresh and the back button?
- What happens when a permission is denied or later revoked?
- Does a deep link work from a cold start and when logged out?

## Release and configuration

- Is the behavior correct with the feature flag both on and off?
- Is a new environment variable, migration or permission required but not mentioned?
- Was a validation, error handler or analytics event removed by accident?
