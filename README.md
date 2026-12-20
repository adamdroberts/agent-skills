# agent-skills

A small collection of [Agent Skills](https://github.com/anthropics/skills) packaged for Claude Code, Codex, Grok Build, Gemini CLI, Google Antigravity, and Meta Muse Code from one canonical source. Each skill lives in its own root folder with `SKILL.md` as the source of truth; per-agent adapters point back at it so there is no drift across runtimes.

## Skills

| Icon | Skill | Path | Summary |
|------|-------|------|---------|
| <img src="deep-documentation/assets/icon.png" width="48" height="48" alt="Open book"> | **deep-documentation** | [deep-documentation/SKILL.md](deep-documentation/SKILL.md) | Create, expand, reorganize, and maintain repository documentation with deep coverage: READMEs, browsable docs, API/reference pages, `llms.txt` / `llms-full.txt`, changelogs, and repo-local agent skills. Use when you want comprehensive docs, LLM-friendly indexes, documentation that stays in sync with code, or guidance for future models on how to use the project. |
| <img src="truthful-coder/assets/icon.png" width="48" height="48" alt="Code brackets and check mark"> | **truthful-coder** | [truthful-coder/SKILL.md](truthful-coder/SKILL.md) | Strict change transparency while editing code, notebooks, configs, or running commands: announce intent, track what actually changed, and disclose every delta (including formatters, lockfiles, and incidental edits). Use when you want no "hidden" repo or environment changes. |

## Install

The recommended path for Claude Code is the plugin marketplace:

```text
/plugin marketplace add adamdroberts/agent-skills
/plugin install deep-documentation@adamdroberts-skills
/plugin install truthful-coder@adamdroberts-skills
```

The marketplace name is `adamdroberts-skills` (the literal `agent-skills` is reserved by Anthropic). Refresh the catalog with `/plugin marketplace update adamdroberts-skills`, then run `/plugin update <name>@adamdroberts-skills` for each installed plugin. Releases use explicit manifest versions, currently `0.1.2`.

Codex can also add this repository as a plugin marketplace:

```bash
codex plugin marketplace add adamdroberts/agent-skills
```

Then use the Codex TUI Plugins panel to install `deep-documentation` or `truthful-coder`.

For **Grok Build**, use the [local marketplace instructions](docs/install.md#grok-build) to load either plugin from this checkout.

For **Antigravity** and **Muse Code**, clone this repository and open the checkout as your workspace. Both use the existing [`.agents/skills/`](.agents/skills/) adapters. In Muse Code, verify discovery from the checkout with:

```bash
muse skills list --source project --trust-workspace
```

For installs into another project, personal installs, Antigravity verification, Gemini CLI, and direct use without an agent runtime, see **[docs/install.md](docs/install.md)**.

## Publish

Run `python3 scripts/package_plugins.py` to build the Claude and OpenAI ZIPs. The [publishing guide](docs/publishing.md) covers Claude's per-folder submissions, OpenAI's ZIP uploads and Grok's GitHub marketplace review. Both plugins share a [privacy policy](PRIVACY.md). They collect no data.

## Agent support

| Agent | Adapter | Notes |
|-------|---------|-------|
| Claude Code (marketplace) | [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json) + per-plugin [plugin.json](deep-documentation/.claude-plugin/plugin.json) | Each skill is its own plugin under marketplace `adamdroberts-skills`; `"skills": ["./"]` loads the root `SKILL.md` directly. |
| Claude Code (project) | [.claude/skills/](.claude/skills/) | Symlinks to the canonical root skill folders. Loaded via `--add-dir` or copied into another project's `.claude/skills/`. |
| Codex (plugin marketplace) | [.agents/plugins/marketplace.json](.agents/plugins/marketplace.json) + [plugins/](plugins/) | Codex-native plugin metadata; each plugin exposes a `skills/` symlink back to the canonical root folder. |
| Codex (repository skills) | [.agents/skills/](.agents/skills/) | Symlinks to the canonical root skill folders. Codex discovers repository skills from `.agents/skills` and follows symlinks. |
| Grok Build | [Terminal catalog](.grok-plugin/marketplace.json) and [editor catalog](.cursor-plugin/marketplace.json) | Each plugin loads its canonical root `SKILL.md`. |
| Google Antigravity | [.agents/skills/](.agents/skills/) | Shared workspace skills for the app, CLI, and IDE. See the install guide for global locations and the legacy `.agent/skills/` path. |
| Meta Muse Code | [.agents/skills/](.agents/skills/) | Shared project skills; the workspace must be trusted. Supports `muse skills` validation, discovery, and personal installs. |
| Gemini CLI | [.gemini/agents/](.gemini/agents/) | Markdown wrappers (not symlinks) because Gemini does not natively load `SKILL.md`. The wrapper reads the canonical `SKILL.md` at runtime. |

## Documentation

- **[docs/](docs/)** — browsable documentation set.
  - [docs/install.md](docs/install.md) — every install path, per agent.
  - [docs/architecture.md](docs/architecture.md) — repo layout, the canonical-folder + adapter pattern, Mermaid diagram of how the distribution paths share one source.
  - [docs/contributing.md](docs/contributing.md) — step-by-step guide for adding a new skill end-to-end (canonical folder, agent adapters, plugin manifests, marketplace entries, validation).
  - [docs/publishing.md](docs/publishing.md) — metadata, icons, archive generation, and directory submission steps.
- **[CHANGELOG.md](CHANGELOG.md)** — append-only history.
- **[llms.txt](llms.txt)** and **[llms-full.txt](llms-full.txt)** — LLM-oriented index and bundled documentation set for ingestion.

## Status

Two skills packaged for Claude Code, Codex, Grok Build, Gemini CLI, Google Antigravity, and Meta Muse Code. Antigravity and Muse Code reuse the existing shared skill adapters. New skills follow the contribution checklist in [docs/contributing.md](docs/contributing.md).
