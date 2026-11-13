# Severity & Priority Guide

Severity describes **impact**. Priority describes **urgency**. A typo on the pricing page is low severity but can be high priority; a crash in a hidden debug menu is high severity but low priority.

## Severity

| Level | Name | Use when | Examples |
|---|---|---|---|
| S1 | Critical / Blocker | Core flow unusable for many users, data loss, security or payment issue, crash on launch, no workaround | Crash on app start; users charged twice; login impossible; personal data exposed |
| S2 | Major | Important feature broken or wrong, a workaround exists or only a subset of users is affected | Checkout fails with one card type; push notifications never arrive on Android 14 |
| S3 | Minor | Feature works but incorrectly in a non-critical way, UI broken but usable | Wrong sort order; button overlaps text on small screens; slow but working screen |
| S4 | Trivial / Cosmetic | No functional impact | Typo; 2px misalignment; wrong icon shade |

## Priority

| Level | Meaning |
|---|---|
| P0 | Stop the line. Hotfix now, block release |
| P1 | Fix in the current sprint / before next release |
| P2 | Fix soon, schedule in backlog |
| P3 | Fix when convenient |

## Quick decision rules

- Money, security, privacy or data loss → at least **S1**.
- Crash → at least **S2**; **S1** if in a core flow or on launch.
- Affects only one OS version / device / locale → usually one level lower than the same bug for everyone, unless that segment is large.
- Regression in a release candidate → raise priority by one level.
- Visible on a marketing, store or onboarding screen → consider raising priority (first impression), not severity.
- Final priority is a product decision; mark it as *suggested* if the user is not the decision maker.
