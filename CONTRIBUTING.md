# Contributing

Open an issue or a pull request against `develop`.

A new mixin needs:

- **Two real uses** in different skills. Say where.
- **Behavior, not implementation.** Name no tool, language, vendor or script. Someone should be able to check each rule.
- **The same shape as the others:** Why, When it applies, Expected behavior, When not to use it.
- **Small size:** 3,500 characters at most.

Changing a mixin:

- Rule numbers are permanent. Add new rules at the end, and never reuse a number.
- Raise the mixin's `version` when a rule changes meaning or is removed.

Use invented examples. Never include private, customer or student data, internal addresses or credentials.

Run the check before you open a pull request:

```bash
python3 scripts/check.py
```
