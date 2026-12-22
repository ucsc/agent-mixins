# Contributing

Open an issue or a pull request against `develop`.

Read the [principles](PRINCIPLES.md) first.

A new mixin needs:

- **Two real uses,** in different skills or in different projects. Say where.
- **Behavior, not implementation.** Name no tool, language, vendor or script. Someone should be able to check each rule.
  If it needs a script or hook to work, it belongs in your own plugin.
- **The same shape as the others:** Paste this, Why, When it applies, Expected behavior, When not to use it.
- **Small size:** 3,500 characters at most.

Changing a mixin:

- Never rename or move a file. People bookmark these links.
- Keep the "Paste this" prompt and the rules in agreement.
- Rule numbers are permanent. Add new rules at the end, and never reuse a number.
- Raise the mixin's `version` when a rule changes meaning or is removed.

Use invented examples. Never include private, customer or student data, internal addresses or credentials.
