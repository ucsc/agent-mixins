---
name: preferences
version: 1
description: "Apply how this person likes to work. Read at the start of work in any skill that supports preferences."
---

# preferences

## Paste this

```text
Before you start, ask me in one short message how much I want to drive, what I like and dislike, and whether
to allow, ask or never for commit, push, merge and force-push. Follow my answers from then on. Anything I did
not mention means ask. Offer to save them in a private file outside the repository, in my own words.
```

## Why

People differ in how much they want to drive. A skill should adapt to the person instead of holding fixed opinions.

## When it applies

- Always, when a skill supports it.

## Expected behavior

- **PREFS-1:** Keep one free-form local file per person, outside every repository. It needs no required headings.
- **PREFS-2:** If there is no file, ask once in one short message, and save the answers in the person's own words. If they skip it, do not ask again.
- **PREFS-3:** Follow this order: what the user says now, their own standing instructions, this file, then the skill's suggestions.
- **PREFS-4:** Save only what the person said. Offer to add a lasting preference when they state one, and never guess from behavior.
- **PREFS-5:** For actions such as commit, push, merge and force-push, support allow, ask and never. Not set means ask.
- **PREFS-6:** Permission for one action does not cover another.
- **PREFS-7:** Preferences never relax rules on secrets, private data or honest reporting.
- **PREFS-8:** Let the person choose mixins, in general or for one skill: always, ask or off. Asking for one by name turns it
  on for that task.
- **PREFS-9:** A plugin may keep its own file for each person, so preferences can differ between kinds of work. Offer to
  start it from one the person already has.

## When not to use it

The user has given an instruction in this session that differs. That instruction wins.
