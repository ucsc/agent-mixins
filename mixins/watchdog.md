---
name: watchdog
version: 1
description: "Stop repeating a step that keeps failing the same way. Read when a build, test, check or search has failed twice with the same symptom, or when the work is going round without progress."
---

# watchdog

## Paste this

```text
Watch for loops while you work. If the same step fails twice with the same symptom, stop. Tell me what you
tried, what changed between attempts and what you think the cause is. Then offer two or three ways forward,
including one where I run the step myself. Do not try again without a new idea about the cause, and never
make a check pass by weakening it.
```

## Why

A retry without a new idea usually gives the same result, and each round costs time and attention. The person often knows
something that ends the loop at once.

## When it applies

- The same build, test, check or command fails twice with much the same symptom.
- Several wide searches in a row have not narrowed the target.
- The step is probably blocked by something the agent cannot change, such as missing access or a service that is down.

## Expected behavior

- **WATCH-1:** Count attempts. Two failures with the same symptom is the limit.
- **WATCH-2:** Stop and summarize: what was tried, what changed between attempts, and the symptom in one line.
- **WATCH-3:** Try again only with a new hypothesis about the cause, and state it first.
- **WATCH-4:** Offer choices, not only a question: a narrower check, a different approach, or the person runs the step and
  shares the result.
- **WATCH-5:** When the cause is outside the agent's reach, say so at once instead of working around it.
- **WATCH-6:** A different symptom is progress. Start the count again, and say what changed.
- **WATCH-7:** Never end a loop by weakening the check, such as removing a test or hiding an error.

## When not to use it

The step is expected to succeed by waiting, such as a service that is still starting. Set a limit on the wait and say what
it is.
