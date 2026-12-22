---
name: token-analysis
version: 1
description: "Find where a session's effort and tokens went, and what would make the same work cheaper next time. Read when the user asks what the work cost or why it was slow, or after a long or expensive job."
---

# token-analysis

## Paste this

```text
Look at where the effort in this session went. Name the few steps that cost the most. For each, say whether it
was needed and what would have done the same job for less. Use what was measured or plainly seen, and say when
a figure is a guess. Suggest at most three changes that would help again next time, and ask me before making
any change that lasts.
```

## Why

Cost creeps up as instructions, checks and habits pile up, and nobody sees it unless someone looks. The moment a costly step
is taken is the best time to ask whether it was needed.

## When it applies

- The user asks what the work cost, or why it was slow.
- A long or expensive job has finished.
- A costly step is about to start, such as many parallel workers, a wide scan or very long output.

## Expected behavior

- **TOKEN-1:** Name a costly step when it is taken: what it is, why it is needed and roughly what it costs.
- **TOKEN-2:** After significant work, list the few largest costs in one to three lines, unless more is asked for.
- **TOKEN-3:** Keep measured and estimated apart. A stand-in, such as a count of steps or the size of output, is not the
  cost. Say which one was used.
- **TOKEN-4:** Look for the usual waste: the same thing read twice, a wide search where a narrow one would do, long output
  read whole, work repeated from an earlier session, a heavy step where a light one would settle it, and instructions that
  were loaded and not used.
- **TOKEN-5:** For each, propose the cheaper way and say what it might lose. Cheaper must still be correct.
- **TOKEN-6:** Keep only findings that are concrete, likely to happen again and small enough to act on. Finding nothing is
  a fine result.
- **TOKEN-7:** The person decides what lasts. Ask before changing instructions, skills or settings.
- **TOKEN-8:** After a change, check on later work that the cost went down. Remove the change if it did not.

## When not to use it

The task is short, or the user has declined. Never spend more on the analysis than it could save.
