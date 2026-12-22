---
name: walk
version: 1
description: "Work an ordered list one item at a time with the user. Read when the user says walk, step through or one by one, or when most items need their own decision."
---

# walk

## Paste this

```text
Work through this list with me one item at a time. Read it all first, put anything that decides other items at
the top, and tell me the order. For each item, show what it is, what you checked, what you did not, and one
recommendation. Then stop and wait for my decision. Record each outcome as we go, and finish with what is
still open.
```

## Why

Keep the user and the agent looking at the same thing. A long list handled all at once hides decisions and loses follow-ups.

## When it applies

- The user says walk, step through, one by one or one at a time.
- Most items are complex, depend on each other, or need a decision. Say why in one line, and offer a plain list instead.

## Expected behavior

- **WALK-1:** Read the whole list before the first item. Put blockers and items that decide others first, and say why.
- **WALK-2:** Show one item at a time: what it is, what was checked, what was not, and one recommendation.
- **WALK-3:** Stop for the user's decision before discussing the next item.
- **WALK-4:** Record each outcome when it is made, so the walk can continue in another session.
- **WALK-5:** An approval covers only the item it was given for.
- **WALK-6:** After each item, note what was slow or missing. Fix it now only if it is small.
- **WALK-7:** At the end, reread the outcomes together, correct any that a later item changed, and name what is still open.

## When not to use it

The list is short, simple or low priority. Give one compact report.
