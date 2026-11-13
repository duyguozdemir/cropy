# Test Design Techniques — Cheat Sheet

Use these to derive cases systematically instead of guessing.

## 1. Equivalence Partitioning
Split each input into classes that the system should treat the same; test one value per class.

*Age field, valid 18–65* → classes: `<18`, `18–65`, `>65`, non-numeric, empty → 5 cases.

## 2. Boundary Value Analysis
Bugs live at edges. For a range `[min, max]` test `min-1, min, min+1, max-1, max, max+1`.

*Password length 8–64* → 7, 8, 9, 63, 64, 65 characters.

## 3. Decision Table
For rules combining several conditions, list every combination and its outcome; each column is a case. Collapse columns whose outcome does not depend on a condition.

| Condition | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Logged in | Y | Y | N | N |
| Has premium | Y | N | – | – |
| **Outcome** | Show content | Show paywall | Show login | Show login |

## 4. State Transition
Draw states and events (e.g. Subscription: `Trial → Active → Cancelled → Expired`). Test every valid transition and at least one invalid one per state (e.g. "Restore" from `Expired` with no receipt).

## 5. Pairwise (All-Pairs)
When there are many parameters (OS × browser × locale × account type), test every **pair** of values at least once instead of every combination. Use a small pairwise table instead of the full cartesian product and say so.

## 6. Error Guessing
Experience-based: double submit, paste from Word with hidden characters, time zone midnight, leap day (Feb 29), DST change, emoji in names, 0 and negative amounts, very large numbers.

## 7. Use-Case / Flow Testing
Main flow + every alternative and exception flow in the story. Each flow becomes at least one end-to-end case.

## Picking techniques quickly

| Feature has… | Use |
|---|---|
| Input fields with ranges/formats | EP + BVA |
| Business rules with if/else | Decision table |
| Status, lifecycle, wizard steps | State transition |
| Many config/platform combinations | Pairwise |
| Any feature | Error guessing + flow testing |
