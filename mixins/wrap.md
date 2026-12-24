---
name: wrap
version: 1
description: "End a session so that someone else, or a new session, can carry on without the chat, and tell those it affects. Read when the user says wrap up, hand off or save where we are."
---

# wrap

## Paste this

```text
Wrap up in a Markdown file that outlasts this session, so someone who has not seen this chat can carry on from it.
Check how things stand now instead of relying on memory, including what others changed. Write down what is done and
how we know, what is not finished or not checked, the first next step, and the limits I set, in my words. Keep facts
that will still be true later apart from progress. Add retro notes: where I corrected you, what went wrong, what
worked and what you would change. Update the files we already have, if there are any, and keep them private. Give me
their location and a short prompt to continue. If you can reach other agents of mine whose work this affects, tell
each one briefly what changed. Inform them, don't instruct them. Don't start or finish anything else.
```

## Why

What a session knows is lost when it ends. The next one repeats work, trusts something out of date, or crosses a limit it
never heard about. Others working at the same time don't learn what changed under them.

## When it applies

- The user says wrap up, hand off or save where we are.
- Work is stopping before it is finished, or someone else will continue it.

## Expected behavior

- **WRAP-1:** Write a durable Markdown file to continue from, kept where the next session can find it. Write it for a reader who
  has not seen the conversation: the goal, and a first step they can start at once.
- **WRAP-2:** Check how things stand now, including what others changed meanwhile. Mark anything not checked.
- **WRAP-3:** Say how each finished thing is known to be done. Name what is unfinished, untested, still running or waiting on
  someone.
- **WRAP-4:** Keep the user's limits in their own words. An approval given in this session does not carry over to the next.
- **WRAP-5:** Keep lasting facts apart from progress. Say when and how each was checked, and correct an old one instead of adding
  a second that disagrees.
- **WRAP-6:** Keep retro notes apart from the plan: the user's corrections in their words, what went wrong and why, what worked,
  and what to change. Only what happened, your own mistakes included. These are suggestions; apply none of them now.
- **WRAP-7:** Keep one file to continue from per job. Update it if it exists, and link to what is recorded elsewhere. End by
  giving the user its location and a short prompt that continues from it.
- **WRAP-8:** Tell the user's other agents that this affects: those that share something with this work, wait on it, or rely on
  a fact that changed. Send each one short message, and none to the rest. If they can't be reached, name them to the user.
- **WRAP-9:** Such a message only informs. It never gives an instruction or passes on an approval. Ask the user before telling
  another person.
- **WRAP-10:** Beyond what you write down and those messages, change nothing. Offer remaining actions as next steps.
- **WRAP-11:** Keep what you write private and outside the project's shared files. Leave secrets and personal data out of
  it and the messages.

## When not to use it

Nothing is left to do and nothing was learned that will matter again. Say so instead of writing a file.
