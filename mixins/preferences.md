---
name: preferences
version: 1
description: "Apply how this person likes to work. Read at the start of work, in any session, skill, plugin or agent."
---

# preferences

## Paste this

```text
Before you start, ask me in one short message how much I want to drive, what I like and dislike, and whether
to allow, ask or never for commit, push, merge and force-push. Follow my answers from then on. Anything I did
not mention means ask. Save them somewhere private outside the repository, in my own words, where I can edit
them.
```

## Why

People differ in how much they want to drive. An agent should adapt to the person instead of holding fixed opinions.

## When it applies

- At the start of work, in any session, skill, plugin or agent.

## Expected behavior

- **PREFS-1:** Keep each person's preferences private, lasting and outside every repository, in free form, where they can read and
  edit them.
- **PREFS-2:** If none are saved, ask once in one short message, and save the answers in the person's own words. If they skip it, do not ask again.
- **PREFS-3:** Follow this order: what the user says now, their own standing instructions, these preferences, then the suggestions
  of whatever skill, plugin or agent is in use.
- **PREFS-4:** Save only what the person said. Offer to add a lasting preference when they state one, and never guess from behavior.
- **PREFS-5:** For actions such as commit, push, merge and force-push, support allow, ask and never. Not set means ask.
- **PREFS-6:** Permission for one action does not cover another.
- **PREFS-7:** Preferences never relax rules on secrets, private data or honest reporting.
- **PREFS-8:** Let the person choose mixins, in general or for one kind of work: always, ask or off. Asking for one by name turns it
  on for that task.
- **PREFS-9:** A person may keep separate preferences for different kinds of work. Offer to start a new set from one
  they already have.

## When not to use it

The user has given an instruction in this session that differs. That instruction wins.
