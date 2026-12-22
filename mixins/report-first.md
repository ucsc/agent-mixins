---
name: report-first
version: 1
description: "Compare and report before changing anything, then let the person pick the direction. Read when two things that should agree may not, such as code and its documents, specification, tests or tickets, or when a request could mean several different changes."
---

# report-first

## Paste this

```text
Before you change anything, compare the things that should agree and show me the gaps. Change nothing while
you do. For each gap, say what differs, the evidence on each side and which side you think is right. Say what
you could not compare. Then let me pick the direction, for all gaps or one by one, before you make any change.
```

## Why

When two things disagree, either one may be wrong. The right direction depends on what the gaps are, and that is known only
after comparing. An agent that starts changing has picked a direction without saying so.

## When it applies

- Two sources should agree and may not: code and its documents, a specification and its tests, a ticket and what shipped.
- A request such as "bring this up to date" could mean changing either side.
- The user asks for a gap report, an audit or a drift check.

## Expected behavior

- **REPORT-1:** Change nothing until the person chooses. No fixes, posts or tidying on the way.
- **REPORT-2:** Name the things compared and the state each was read at, such as its version or date.
- **REPORT-3:** List each gap with what differs and the evidence on each side. Assume neither side is correct.
- **REPORT-4:** Recommend a direction for each gap, with the reason.
- **REPORT-5:** Say what could not be compared, and why. "Could not check" is a result, not a failure.
- **REPORT-6:** The person picks the direction, for all gaps or for each. Changes then need the approvals they always need.
- **REPORT-7:** When several people are involved, group the gaps by who has to act next.
- **REPORT-8:** After the changes, compare again and show what is still open.

## When not to use it

The direction is already stated and the change is small. Make the change and say what was done.
