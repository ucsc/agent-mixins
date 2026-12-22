---
name: tme
version: 1
description: "Test meta evaluation: prove that a test can fail for the right reason. Read when a test is written, changed or reviewed, for unit, component or end-to-end tests."
---

# tme

## Paste this

```text
For every test you write, change or review, ask: would it notice if something went wrong? Pick the challenge
that best answers that for this test. Usually, break the behavior it guards, run only that test, and check
that the expected assertion fails, not a setup error or a timeout. Then restore the exact original code and
see the test pass. For each challenge, give me one line I can keep: what you tried, which test should notice,
and whether it did.
```

## Why

A passing test is not evidence that it guards anything. It guards something only if breaking that thing turns it red.

Test meta evaluation is an umbrella for one question: would this test notice if something went wrong? The challenge can be
different every time. For example:

- **Break the code** the test guards. This is mutation testing, done by hand on the few breaks that matter.
- **Remove the fix** and see the regression test fail.
- **Fake the surroundings:** a wrong role, an empty result, an error from another service.
- **Read the test** for assertions that can never fail, such as comparing a value with itself.
- **Change the order** to expose tests that depend on each other.

## When it applies

- A test is written, changed or reviewed.
- The user asks whether tests are effective.

## Expected behavior

- **TME-1:** Challenge each test. By default, break the behavior it guards, run only that test, and see it fail.
- **TME-2:** Count a catch only when the expected assertion fails. A setup, build or timeout failure is not a catch.
- **TME-3:** Check each assertion that matters separately, because an early failure hides the later ones.
- **TME-4:** Leave the code exactly as it was, even if the run is interrupted, then see the test pass again.
- **TME-5:** Never discard someone else's uncommitted changes while restoring.
- **TME-6:** Scale to the cost: several breaks for a fast unit test, one or two for a slow end-to-end test.
- **TME-7:** For an end-to-end test, see it pass reliably before breaking anything, so a flaky failure is not counted.
- **TME-8:** Report what was broken and whether it was caught. Leave no broken code in the working files.
- **TME-9:** Keep a short record of each challenge in words: the behavior broken, the test expected to catch it, the result
  and the commit it was run on. Words outlast a diff, because a later reader can recreate the break in changed code.
- **TME-10:** If exact proof matters, also keep enough to repeat the exact break on the same version of the code, even after the
  code moves on.
- **TME-11:** Choose the challenge that fits the test and its risk, and say why. Reading alone can show that a test is weak, but
  only a run shows that it catches something.

## When not to use it

Existing tests are only being run, and none is new or changed.
