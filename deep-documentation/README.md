# Deep Documentation

Create and maintain comprehensive repository documentation grounded in the actual project. Deep Documentation guides a coding agent through inspecting the source, organizing documentation for different audiences, and updating READMEs, guides, API references, changelogs, and LLM-friendly indexes together.

Use it when onboarding information is incomplete, documentation has fallen behind the code, or a project needs a browsable documentation set. The skill also covers `llms.txt`, `llms-full.txt`, and repository-local agent guidance so future sessions can find the right information.

## Install and use

In Claude Code:

```text
/plugin marketplace add adamdroberts/agent-skills
/plugin install deep-documentation@adamdroberts-skills
/deep-documentation:deep-documentation Refresh this repository's documentation from the source.
```

In Codex, add the marketplace with `codex plugin marketplace add adamdroberts/agent-skills`, install Deep Documentation from `/plugins`, and ask:

```text
Use $deep-documentation to update the README, setup guide, and LLM indexes for this repository.
```

The agent needs access to the relevant repository and permission to edit its documentation. This is an instruction-based skill: it uses the host agent's available tools, and its output needs review. It does not supply a separate documentation engine, connector, or hosted service.

In Grok Build, enable the plugin for your project and try this prompt.

```text
Use Deep Documentation to compare the README with the project and update the setup instructions.
```

## Privacy and support

This skill runs through your coding assistant and requires no separate account, credentials or service. It collects no data. See the [privacy policy](https://github.com/adamdroberts/agent-skills/blob/main/PRIVACY.md) for how your assistant and its tools handle project files.

Read the [skill instructions](SKILL.md), [installation guide](https://github.com/adamdroberts/agent-skills/blob/main/docs/install.md), or [report an issue](https://github.com/adamdroberts/agent-skills/issues). Published by [Adam Roberts](https://github.com/adamdroberts) under the [MIT license](https://github.com/adamdroberts/agent-skills/blob/main/LICENSE).
