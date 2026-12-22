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

How to meet the rules is up to you. A capable model can follow them as written. A plugin can add its own scripts where exact
steps matter. A better model may do it differently next year, and the concept still holds.

If you build one, say which mixin and version it follows, for example `Implements: agent-mixins tme v1`.

## Choosing mixins

Only a short index loads by default. A mixin's text is read when it is used.

- **In the moment:** ask for it by name, as in "walk these with me".
- **In a skill:** point to the mixins that suit it.
- **For yourself:** list your choices in your preferences, such as "walk: always for pull requests" or "resume: off".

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

Or copy the `skills/mixins` folder into your own skills folder. The rules are plain Markdown in [`skills/mixins/references/`](skills/mixins/references/), so other agents can read them too.

## Contributing

Ideas and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
