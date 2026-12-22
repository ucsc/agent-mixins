---
name: walk
version: 1
description: "Work an ordered list one item at a time with the user, looking forward at open items or back at finished ones. Read when the user says walk, step through, one by one or look back, or when most items need their own decision."
---

# walk

## Paste this

```text
Work through this list with me one item at a time. Read it all first, put anything that decides other items at
the top, and tell me the order. For each item, show what it is, what you checked, what you did not, and one
recommendation. Then stop and wait for my decision. Record each outcome as we go.
If the items are already finished, look back instead: compare how things worked before with how they work now,
check that against what I wanted, and recommend keep, adjust or undo.
When an outcome changes something, check again whatever it affects. Finish when a pass changes nothing, or when
we reach the finish line I set, such as "all critical ones fixed". Then tell me what is still open.
```

## Why

Keep the user and the agent looking at the same thing. A long list handled all at once hides decisions and loses follow-ups.

## Two directions

- **Look forward:** the items are open. Settle what to do with each one.
- **Look back:** the items are finished. Check that they did what was wanted and broke nothing. Do it while undoing is still
  cheap, such as after a batch of changes and before a release.

The same rules apply both ways. A look back often starts from the list a look forward left behind.

## When it applies

- The user says walk, step through, one by one, one at a time or look back.
- Most items are complex, depend on each other, or need a decision. Say why in one line, and offer a plain list instead.

## Expected behavior

- **WALK-1:** Read the whole list before the first item. Put blockers and items that decide others first, and say why.
- **WALK-2:** Show one item at a time: what it is, what was checked, what was not, and one recommendation.
- **WALK-3:** Stop for the user's decision before discussing the next item.
- **WALK-4:** Record each outcome when it is made, so the walk can continue in another session.
- **WALK-5:** An approval covers only the item it was given for.
- **WALK-6:** After each item, note what was slow or missing. Fix it now only if it is small.
- **WALK-7:** At the end, reread the outcomes together, correct any that a later item changed, and name what is still open.
- **WALK-8:** Say which way the walk looks. When looking back, name the goals each item is checked against, and recommend
  keep, adjust or undo.
- **WALK-9:** When looking back, check again instead of trusting the first verdict. Compare before and after, and include
  records, files and habits that are older than the change.
- **WALK-10:** Iterate until it converges. When an outcome changes something, check again whatever it affects, and finish when
  a pass changes nothing. If each pass keeps finding more, say so and ask how to go on.
- **WALK-11:** Let the user set the finish line in their own words, such as "all critical ones", "all tests pass" or "every
  issue in this sprint". Say how you read it, show progress against it, and list what falls outside it as still open.

## When not to use it

The list is short, simple or low priority. Give one compact report.
