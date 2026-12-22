---
name: effort
version: 1
description: "Use the cheapest check that can settle the question, and agree how deep to go before spending. Read before validating a change, reviewing or investigating, or before any step that is slow or costly."
---

# effort

## Paste this

```text
Use the least effort that can settle each question. There are three kinds of check: inspecting the
work without running it (reading, linting, building), running the tests, and probing the running system.
Start with the cheapest and narrowest, and move up only when it cannot answer, saying why. Before anything
slow or costly, give me the levels to choose from with a rough cost for each and your recommendation, and ask
me once at the start. Say which steps I should run myself. At the end, tell me the level you reached, which
kind of check each finding rests on, and what you did not check.
```

## Why

Broad checks feel thorough, but they cost time and bury the answer. The person usually knows how sure they need to be before
the work starts. Asked halfway through, the cheaper work is already spent.

The three kinds of check show different things. Inspecting shows what the work says and whether it is well formed.
Tests show what they cover. A probe shows what really happens. A finding is only as strong as the kind of check behind it.

## When it applies

- A change needs validating, or a review or investigation could go to several depths.
- A step is slow, costly or touches something shared.

## Expected behavior

- **EFFORT-1:** Tell three kinds of check apart, from cheap to costly: inspecting the work without running it, such as
  reading, linting or building; running the tests; and probing the running system. For work that is not software, use
  the nearest equivalents. Within each kind, go from narrow to wide. The types of test depend on the project, so order
  the ones it has the same way. For example, a web application may have unit, component and end-to-end tests, and a
  library only unit and integration tests.
- **EFFORT-2:** Start at the lowest level that could settle the question. Move up only when that level cannot answer, and
  say why.
- **EFFORT-3:** Ask once, before the work, how deep to go. Give a few named levels, a rough cost for each and one
  recommendation that follows from the risk of the change.
- **EFFORT-4:** Small ordinary steps need no question. Ask before slow, costly or shared ones.
- **EFFORT-5:** Make clear who runs what: the agent, the person, or a split.
- **EFFORT-6:** With no answer and nothing blocked, take the narrower path.
- **EFFORT-7:** Keep to the agreed depth. If the findings call for more, say what and ask. Give deep work a limit in time
  or cost.
- **EFFORT-8:** Report the level reached and what was left unchecked. For each finding, say which kind of check it rests
  on.

## When not to use it

The user has already said how deep to go, or every level is cheap.
