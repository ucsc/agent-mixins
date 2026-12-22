---
name: branch-survey
version: 1
description: "Survey every developer's branches and sort each by state: merged, ready to merge, waiting, needs a pull request, needs updating or inactive. Then propose how to consolidate them. Read when the user asks what branches are open, what needs merging or what is waiting, or wants branches cleaned up or consolidated."
---

# branch-survey

## Paste this

```text
Survey all the branches in this repository, everyone's, not only mine. Put each in one state: merged, ready
to merge, waiting, needs a pull request, needs updating, or inactive. For each, tell me the owner, its
target, how far it is ahead and behind, when it last changed, and for waiting ones, who it waits on. Group
them by who has to act next, with mine first, and give one next step for each. Change nothing while you
survey. Then propose a plan to consolidate: remove what is merged, combine branches that hold the same work,
update the ones that are behind, and open pull requests for finished work. Ask me before each step.
```

## Why

Finished work gets stranded on branches. A fix can sit unmerged while its ticket stays open, or get written twice because
nobody saw the first one. A survey shows what is done, what is stuck and who can move it. Consolidating afterwards leaves
fewer branches, each with a clear purpose.

## When it applies

- The user asks what branches are open, what needs merging, or what is waiting.
- The user wants branches cleaned up or consolidated.
- Before a release, or before starting work that may already exist on a branch.

## Expected behavior

- **BRANCH-1:** Bring the local view up to date first, without changing any branch, and say when that was done.
- **BRANCH-2:** List every branch, everyone's, including those that exist only on the shared copy. Say what was left out.
- **BRANCH-3:** Put each branch in exactly one state: merged, ready to merge, waiting, needs a pull request, needs
  updating, or inactive. Use the project's own words for these if it has them.
- **BRANCH-4:** Decide "merged" by content, not only by history. Work can be in the target under different commits.
- **BRANCH-5:** For each branch, give the owner, the target, how far it is ahead and behind, when it last changed, and the
  ticket or pull request it belongs to.
- **BRANCH-6:** For a waiting branch, say who or what it waits on: a reviewer, the author, a check or a decision.
- **BRANCH-7:** Group the result by who has to act next, with the reader's own items first.
- **BRANCH-8:** Give one recommended next step for each branch. Say so when the state is unclear.
- **BRANCH-9:** Change nothing while surveying. Merging, deleting, rebasing and posting each need their own approval.
- **BRANCH-10:** Never recommend deleting unmerged work without asking its owner.
- **BRANCH-11:** Give the time the survey was read at, because branches move.
- **BRANCH-12:** After the survey, propose a plan to consolidate: remove what is merged, combine branches that hold the
  same work, update those that are behind, and open pull requests for finished work.
- **BRANCH-13:** Carry out the plan one step at a time, safest first, with approval for each. Before removing or combining
  a branch, show that nothing is lost: every change is in the target or in the branch that is kept.
- **BRANCH-14:** Survey again afterwards, and show what changed and what is left.

## When not to use it

The question is about one branch. Answer for that branch.
