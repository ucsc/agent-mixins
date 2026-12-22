# agent-mixins

Working patterns that any agent skill can apply. We call them mixins: each one changes *how* work is done and combines with
the skill that owns the task.

- **walk:** work a list one item at a time, together
- **resume:** save progress and continue later without repeating work
- **prove-or-debunk:** settle a claim with an experiment and a control
- **preferences:** adapt to how each person likes to work
- **tme:** test meta evaluation, which proves a test can fail for the right reason

## What is a mixin?

The word comes from programming ([background](https://en.wikipedia.org/wiki/Mixin)). In languages such as C++ and JavaScript, a mixin is a small piece of behavior that you add
to a class without making it the class's parent. The class keeps its own job and gains one more ability, and the same mixin
can be added to many classes.

Using the word for agent skills is our own idea, not an official feature of Claude Code or any other tool. A mixin here is just
a short Markdown file that a skill reads. We use it like this:

- **A skill owns a task,** such as reviewing a pull request or running tests.
- **A mixin adds a way of working,** such as going one item at a time. It has no task of its own.
- **They combine.** "Review these pull requests, and walk them" uses the review skill with the walk mixin.
- **Several can apply at once.** Walk can set the pace while prove-or-debunk settles each item.

One difference: a code mixin brings its implementation with it. Ours brings the expected behavior, and the skill, plugin or
model supplies the implementation.

Without mixins, every skill would repeat the same instructions, and the copies would slowly disagree.

## Behavior here, implementation in your plugin

Each mixin states its intent and the behavior to expect, as short numbered rules such as `TME-2`. It names no tool, language
or script. A capable model can meet the rules in its own way, and a better model can do so differently next year.

A plugin that uses a mixin often should also ship a concrete implementation: a tested, durable script or guide that fits its
own tools and follows good engineering practice when it is written. See [Implementing a mixin](docs/implementing.md).

## Install

```text
/plugin marketplace add ucsc/agent-mixins
/plugin install agent-mixins@agent-mixins
```

The rules are plain Markdown in [`skills/mixins/references/`](skills/mixins/references/), so other agents can read them too.

## Contributing

Ideas and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
