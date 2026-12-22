# Implementing a mixin

The mixin says what must be true. Your plugin decides how.

1. **Say what you implement.** Name the mixin and its version where your implementation lives: `Implements: agent-mixins tme v1`.
2. **Script the parts that must be exact,** such as saving state, checking for stale results or restoring files. Leave judgment
   to the model.
3. **Make scripts durable:** `--help`, clear errors, no hidden side effects, safe to run twice, and tests.
4. **Map tests to rules.** Name the rule each test covers, such as `TME-4`, so a gap is easy to see.
5. **List any rule you don't meet,** and why.
6. **Replace scripts freely.** When a model or tool does the job better without one, delete it. The rules still hold.

## Depending on this plugin

Add it to your `plugin.json`:

```json
"dependencies": [
  { "name": "agent-mixins", "marketplace": "agent-mixins", "version": "^0.1.0" }
]
```

Your marketplace must also list `agent-mixins` in `allowCrossMarketplaceDependenciesOn`, or your plugin will not load for
someone who has not installed this one. See
[Plugin dependencies](https://code.claude.com/docs/en/plugin-dependencies).
