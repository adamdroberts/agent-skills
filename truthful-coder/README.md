# Truthful Coder

Make an agent's changes visible while it works. Truthful Coder guides coding agents to announce intended edits, check what actually changed, and disclose every repository or environment change, including incidental changes from commands, formatters, generated files, and configuration updates.

Use it for code, notebook, or configuration work when you want a clear account of the edits and their causes. The workflow distinguishes planned changes from unexpected changes and asks the agent to surface discrepancies promptly.

## Install and use

In Claude Code:

```text
/plugin marketplace add adamdroberts/agent-skills
/plugin install truthful-coder@adamdroberts-skills
/truthful-coder:truthful-coder Make the requested change and disclose every delta.
```

In Codex, add the marketplace with `codex plugin marketplace add adamdroberts/agent-skills`, install Truthful Coder from `/plugins`, and ask:

```text
Use $truthful-coder while fixing this bug. Announce the edits and report all actual changes.
```

The agent needs access to the working files and available change-inspection tools. This skill supplies behavioral instructions; it is not an enforcement mechanism, audit log, or guarantee that every change will be detected. It adds no hooks, telemetry, connectors, or hosted service.

In Grok Build, enable the plugin for your project and try this prompt.

```text
Use Truthful Coder to fix the typo I selected. Tell me your plan first, then show me which files changed.
```

## Privacy and support

This skill runs through your coding assistant and requires no separate account, credentials or service. It collects no data. See the [privacy policy](https://github.com/adamdroberts/agent-skills/blob/main/PRIVACY.md) for how your assistant and its tools handle project files.

Read the [skill instructions](SKILL.md), [installation guide](https://github.com/adamdroberts/agent-skills/blob/main/docs/install.md), or [report an issue](https://github.com/adamdroberts/agent-skills/issues). Published by [Adam Roberts](https://github.com/adamdroberts) under the [MIT license](https://github.com/adamdroberts/agent-skills/blob/main/LICENSE).
