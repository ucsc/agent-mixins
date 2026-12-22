---
name: tme
version: 1
description: "Test meta evaluation: prove that a test can fail for the right reason. Read when a test is written, changed or reviewed, for unit, component or end-to-end tests."
---

# tme

## Why

A passing test is not evidence that it guards anything. It guards something only if breaking that thing turns it red.

## When it applies

- A test is written, changed or reviewed.
- The user asks whether tests are effective.

## Expected behavior

- **TME-1:** Break the behavior the test guards, run only that test, and see it fail.
- **TME-2:** Count a catch only when the expected assertion fails. A setup, build or timeout failure is not a catch.
- **TME-3:** Check each assertion that matters separately, because an early failure hides the later ones.
- **TME-4:** Restore the exact original bytes, even if the run is interrupted, then see the test pass again.
- **TME-5:** Never discard someone else's uncommitted changes while restoring.
- **TME-6:** Scale to the cost: several breaks for a fast unit test, one or two for a slow end-to-end test.
- **TME-7:** For an end-to-end test, see it pass reliably before breaking anything, so a flaky failure is not counted.
- **TME-8:** Report what was broken and whether it was caught. Leave no broken code or probe files behind.

## When not to use it

Existing tests are only being run, and none is new or changed.
