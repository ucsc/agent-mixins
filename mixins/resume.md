---
name: resume
version: 1
description: "Save and resume a long job, such as work on issues, pull requests, builds or tests, without repeating what is finished. Read before a job that may outlast the session, or when the user says continue or pick up where we left off."
---

# resume

## Paste this

```text
Do this job so it can stop at any point and continue in a new session. Save progress to a file outside the
repository after every item, with what each result depends on. When you resume, read that file instead of
relying on chat, tell me what is done, what is next and what may be out of date, and rerun anything whose
inputs changed.
```

## Why

Any long job can stop at any point. Chat memory is not a record, and repeating finished work wastes time and can give a different answer.

## When it applies

- A job has many items, slow steps, or may outlast the session.
- The user says resume, continue or pick up where we left off.

## Expected behavior

- **RESUME-1:** Save after every item, not at the end. A crash loses one item at most.
- **RESUME-2:** Keep each result with everything it depends on, such as commits, inputs and tool version. If any of them changed, run it again.
- **RESUME-3:** Never save a failed or cut-short run as a result.
- **RESUME-4:** Resume from the saved files, not from chat. Say what is settled, what is next and what may be stale.
- **RESUME-5:** Read the live state again before any write that others can see.
- **RESUME-6:** Keep saved state private and outside the project repository, with no secrets or personal data.

## When not to use it

The job is short enough to repeat cheaply.
