# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A public Claude Code plugin made only of Markdown. Each mixin describes a *way of working* (walk, resume, tme and so on) that
combines with whatever skill owns the task. There is no code, build or test suite, on purpose: an earlier `scripts/check.py`
and implementation guide were removed to keep the repository concepts only. Don't add scripts, hooks or tooling.

Read [PRINCIPLES.md](PRINCIPLES.md) and [CONTRIBUTING.md](CONTRIBUTING.md) before changing a mixin. They hold the rules on
content, size, stable file paths and permanent rule numbers.

## Commands

```bash
claude plugin validate .   # check the plugin manifest and skill
wc -m mixins/*.md          # each mixin must be at most 3,500 characters
```

Two warnings are expected and do not fail validation: the missing icon, and this file at the plugin root (it is for people
working on the repository, not for plugin users).

## How it fits together

- `.claude-plugin/plugin.json` exposes `./mixins` as one skill, not one skill per mixin. `marketplace.json` lists this
  repository as its own marketplace.
- `mixins/SKILL.md` is the only entry point. Its `description` is what loads by default and what triggers the skill. Its body
  routes to one mixin file, which is read only when needed.
- Each mixin is used in two ways: through that skill, and directly by people who paste its "Paste this" prompt or give an
  agent the GitHub link. So every file must make sense on its own, and the prompt must match the numbered rules.
- Other plugins implement these mixins and cite them by rule number and version (`Implements: agent-mixins tme v1`). Nothing
  here may name those plugins.

## Keeping files in step

Adding a mixin, or changing what one covers, touches several places:

- The mixin list in `README.md`
- The routing list in `mixins/SKILL.md`, and the trigger phrases in its `description`
- For a new mixin, the `description` in both `plugin.json` and `marketplace.json`, which are kept identical

There are two separate versions:

- `version` in a mixin's frontmatter goes up only when a rule changes meaning or is removed. Adding a rule does not raise it.
- `version` in `plugin.json` is the release version. History raises the minor number for a new mixin or new rules, and the
  patch number for wording changes to a mixin.

## Branches

Work goes to `develop`; pull requests target it. `main` is what users get: the README sends people to links on `main` as the
latest version.

Commit subjects use `feat:` or `docs:` followed by a plain sentence about the behavior.
