# agent-mixins

Working patterns for AI agents. Add one to any session, skill, plugin or agent. We call them mixins: each one changes *how*
work is done and combines with whatever owns the task.

They are not tied to one kind of project. Most are general rules for getting through a list of work with an agent.

- [walk](mixins/walk.md): work a list one item at a time, together, looking forward or back
- [resume](mixins/resume.md): save progress and continue later without repeating work
- [prove-or-debunk](mixins/prove-or-debunk.md): settle a claim with an experiment and a control
- [preferences](mixins/preferences.md): adapt to how each person likes to work
- [tme](mixins/tme.md): test meta evaluation, which asks whether a test would notice if something went wrong
- [retro](mixins/retro.md): let the work improve how the work is done, in this session and the next
- [watchdog](mixins/watchdog.md): stop repeating a step that keeps failing the same way
- [effort](mixins/effort.md): use the cheapest check that settles the question, and agree the depth first
- [report-first](mixins/report-first.md): compare and report the gaps before changing anything
- [token-analysis](mixins/token-analysis.md): find where the effort went, and how to spend less next time
- [survey](mixins/survey.md): look across a whole list first, to sort, measure and rank it before working on it
- [wrap](mixins/wrap.md): end a session with a file the next one can continue from, and tell the other agents it affects

## Use one

Nothing to install. Pick whichever is easiest:

- **Paste it.** Open a mixin above and copy its "Paste this" prompt into any AI tool.
- **Give your agent the link.** For example:

  ```text
  Read https://github.com/ucsc/agent-mixins/blob/main/mixins/tme.md and follow it for this task.
  ```

  Links to `main` always give the latest version. To keep one fixed version, press `y` on the GitHub page and use that link.
- **Install the skill,** if you use these often. See [Install](#install).

## What is a mixin?

The word comes from programming ([background](https://en.wikipedia.org/wiki/Mixin)). In languages such as C++ and JavaScript, a mixin is a small piece of behavior that you add
to a class without making it the class's parent. The class keeps its own job and gains one more ability, and the same mixin
can be added to many classes.

This is our own use of the word, not a feature of Claude Code or of the Agent Skills format. A mixin here is just a short
Markdown file that a skill reads. (Docker Sandboxes also has "mixin" kits, which add tools and permissions to a sandbox. Those
are unrelated.) We use it like this:

- **A skill owns a task,** such as reviewing a pull request or running tests.
- **A mixin adds a way of working,** such as going one item at a time. It has no task of its own.
- **They combine.** "Review these pull requests, and walk them" uses the review skill with the walk mixin.
- **Several can apply at once.** Walk can set the pace while prove-or-debunk settles each item.

One difference: a code mixin brings its implementation with it. Ours brings the expected behavior, and the skill, plugin or
model supplies the implementation.

Without mixins, every skill would repeat the same instructions, and the copies would slowly disagree.

## Concepts only

This repository has no scripts, hooks or implementations, on purpose. Each mixin says why it exists and what behavior to
expect, as short numbered rules such as `TME-2`. It names no tool or language.

Every mixin follows the same short [principles](PRINCIPLES.md).

How to meet the rules is up to you. A capable model can follow them as written. A plugin can add its own scripts where exact
steps matter. A better model may do it differently next year, and the concept still holds.

The mixin is the principle. Your own skills and guides can repeat it and reinforce it in your project's words, which helps
when you can read a mixin here but not change it. Where your guide and the mixin differ, your guide says how it works for you.

If you build one, say which mixin and version it follows, for example `Implements: agent-mixins tme v1`.

## Choosing mixins

Only a short index loads by default. A mixin's text is read when it is used.

- **In the moment:** ask for it by name, as in "walk these with me".
- **In a skill:** point to the mixins that suit it.
- **For yourself:** list your choices in your preferences, such as "walk: always for pull requests" or "resume: off".

## Status: patterns we are testing

These come from daily use. They are not proven best practices. We have not yet measured whether each one changes what a model
does, and strong models may already do some of this. We plan to run the same tasks with and without a mixin, publish what we
find, and cut rules that make no difference.

What shaped them:

- [SkillsBench](https://arxiv.org/abs/2602.12670): skills raised average pass rates, and small, focused ones beat large bundles.
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988): always-loaded context files generally did not improve success, and
  raised cost by over 20% on average.
- [Agent Skills best practices](https://agentskills.io/skill-creation/best-practices): add what the agent lacks, and leave out
  what it knows.
- [Anthropic's skill guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): be concise,
  load details only when needed, and test with and without.

## Related work

- [nbp-skillforge](https://github.com/nbpadilha/nbp-skillforge) builds skills from shared text and checks for drift. It
  shares the text itself; we share the expected behavior.
- [weftworks](https://github.com/dfedoryshchev/weftworks) is a set of conventions and skills for working with coding agents.
- [superpowers](https://github.com/obra/superpowers) has full workflow skills, including verification before completion.

## Install

```text
/plugin marketplace add ucsc/agent-mixins
/plugin install agent-mixins@agent-mixins
```

Updates are off by default. To get new and changed mixins automatically, run `/plugin`, open the **Marketplaces** tab, select
`agent-mixins` and turn on auto-update. To update once by hand, run `claude plugin update agent-mixins@agent-mixins` in your
shell.

Or copy the `mixins` folder into your own skills folder. The rules are plain Markdown in [`mixins/`](mixins/), so other agents can read them too.

## Contributing

Ideas and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
