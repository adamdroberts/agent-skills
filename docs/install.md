# Install

The same canonical skills are exposed through several distribution paths. Pick the one that matches your agent.

Read the skill instructions for [Deep Documentation](../deep-documentation/SKILL.md) or [Truthful Coder](../truthful-coder/SKILL.md). [Adam Roberts](https://github.com/adamdroberts) publishes both under the [MIT license](../LICENSE). See the [privacy policy](../PRIVACY.md) or [report an issue](https://github.com/adamdroberts/agent-skills/issues).

## Claude Code — plugin marketplace (recommended)

Install remotely with no clone. Inside Claude Code:

```text
/plugin marketplace add adamdroberts/agent-skills
/plugin install deep-documentation@adamdroberts-skills
/plugin install truthful-coder@adamdroberts-skills
```

Try either skill in a project you want to edit.

```text
/deep-documentation:deep-documentation Refresh this repository's documentation from the source.
/truthful-coder:truthful-coder Make the requested change and disclose every delta.
```

To pull updates later:

```text
/plugin marketplace update adamdroberts-skills
/plugin update deep-documentation@adamdroberts-skills
/plugin update truthful-coder@adamdroberts-skills
```

The marketplace name is `adamdroberts-skills` (the literal `agent-skills` name is reserved by Anthropic for official use). The two plugins use the same names as the skills they ship.

Manifests:

- Marketplace catalog: [`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json)
- Per-plugin manifests: [`deep-documentation/.claude-plugin/plugin.json`](../deep-documentation/.claude-plugin/plugin.json) and [`truthful-coder/.claude-plugin/plugin.json`](../truthful-coder/.claude-plugin/plugin.json)

Each plugin manifest sets `"skills": ["./"]` so the `SKILL.md` at the plugin root is loaded directly. The `name` field in the SKILL.md frontmatter determines the invocation name.

Both Claude manifests specify version `0.1.4`. Maintainers must increment the version with each release so installed plugins receive the update. See [publishing.md](publishing.md) for release packaging and directory submissions.

## Claude Code — project skills

Useful when you want the skills available in a single project without going through the marketplace.

### Option A: clone and add this repo as a directory

```bash
git clone https://github.com/adamdroberts/agent-skills.git
claude --add-dir /path/to/agent-skills
```

Claude Code then discovers the skills via `.claude/skills/<name>/SKILL.md` (the entries in [`.claude/skills/`](../.claude/skills/) are symlinks to the canonical root folders).

### Option B: copy or symlink into your own project

From your other project:

```bash
mkdir -p .claude/skills
ln -s /path/to/agent-skills/deep-documentation .claude/skills/deep-documentation
ln -s /path/to/agent-skills/truthful-coder .claude/skills/truthful-coder
```

If your environment does not preserve symlinks, copy the root skill folder instead:

```bash
cp -R /path/to/agent-skills/deep-documentation .claude/skills/deep-documentation
```

### Option C: install personally

Drop the same symlink/copy under `~/.claude/skills/<name>/` to make a skill available across all your Claude Code sessions.

See [`.claude/README.md`](../.claude/README.md) for a focused Claude Code-only summary.

## Codex — plugin marketplace

Install the marketplace from a local checkout or from GitHub:

```bash
codex plugin marketplace add adamdroberts/agent-skills
```

Then open Codex, go to the Plugins panel, and install `deep-documentation` or `truthful-coder` from the `adamdroberts-skills` marketplace.

To ask for a skill by name, try one of these prompts.

```text
Use $deep-documentation to update the README, setup guide, and LLM indexes for this repository.
Use $truthful-coder while fixing this bug. Announce the edits and report all actual changes.
```

If you had already added the marketplace before Codex plugin manifests were present, refresh the cached checkout:

```bash
codex plugin marketplace upgrade adamdroberts-skills
```

Codex metadata lives in:

- Marketplace catalog: [`.agents/plugins/marketplace.json`](../.agents/plugins/marketplace.json)
- Per-plugin manifests: [`plugins/deep-documentation/.codex-plugin/plugin.json`](../plugins/deep-documentation/.codex-plugin/plugin.json) and [`plugins/truthful-coder/.codex-plugin/plugin.json`](../plugins/truthful-coder/.codex-plugin/plugin.json)

Each Codex plugin manifest sets `"skills": "./skills/"`. The `skills/` entries are symlinks back to the canonical root skill folders, which keeps Codex's string-path manifest shape separate from Claude Code's `"skills": ["./"]` plugin shape.

## Grok Build

The [Grok terminal](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md) can load the [local marketplace](../.grok-plugin/marketplace.json). From the root of a checkout you trust, add the catalog and install either or both plugins.

```bash
grok plugin marketplace add "$PWD"
grok plugin install deep-documentation --trust
grok plugin install truthful-coder --trust
```

The `--trust` flag authorizes the plugin to run. Inspect the source before using it. Open `/plugins` to check which plugins are enabled and `/skills` to check discovery.

The [Grok Build editor](https://docs.grok.com/build/agents-window/reference/plugins) uses [a separate catalog](../.cursor-plugin/marketplace.json) in the same Git repository. Open **Customize** to manage available plugins. For a [team marketplace](https://docs.grok.com/build/agents-window/plugins), choose **Import from a repository** and enter the GitHub repository URL. See [publishing](publishing.md#grok-marketplace) for review prompts and distribution details. Neither skill needs separate credentials or a server.

## Codex — repository skills

Codex discovers repository skills from `.agents/skills/<name>/SKILL.md` and follows symlinks. The repo wires this for you: [`.agents/skills/`](../.agents/skills/) contains symlinks to the canonical root folders.

To use the skills:

- Launch Codex from a checkout of this repo, or
- Copy/symlink individual root skill folders into a Codex skill location for another project.

To enable or disable a skill without removing the symlink, copy the relevant snippet from [`.codex/config.example.toml`](../.codex/config.example.toml) into `~/.codex/config.toml`:

```toml
[[skills.config]]
path = "/path/to/agent-skills/.agents/skills/deep-documentation/SKILL.md"
enabled = true
```

## Shared project install — Codex, Antigravity, and Muse Code

The existing [`.agents/skills/`](../.agents/skills/) directory serves all three agents. When you open this checkout as your workspace, its symlinks resolve to the canonical root skill folders.

To use the skills in another project, run these commands from that project's root, replacing `/path/to/agent-skills` with the absolute path to this checkout:

```bash
mkdir -p .agents/skills
ln -s /path/to/agent-skills/deep-documentation .agents/skills/deep-documentation
ln -s /path/to/agent-skills/truthful-coder .agents/skills/truthful-coder
```

Keep the source checkout at that path. If your filesystem or agent cannot follow symlinks, copy the canonical folders instead of creating links:

```bash
mkdir -p .agents/skills
cp -R /path/to/agent-skills/deep-documentation .agents/skills/deep-documentation
cp -R /path/to/agent-skills/truthful-coder .agents/skills/truthful-coder
```

Choose either links or copies, and use empty destination paths. Copying the adapter entries themselves can leave broken relative links. Copies need to be refreshed after updates; symlinks read the current checkout. On a Git checkout without symlink support, replace the link placeholder files with copies of the canonical folders.

## Google Antigravity

Antigravity's app, CLI, and IDE discover workspace skills at `.agents/skills/<name>/SKILL.md`. Open this checkout as the workspace, or use the shared project install above. The existing adapters provide both skills without additional manifests.

For a personal install, copy the canonical folders into the location for your Antigravity surface:

| Surface | Global skill directory |
|---------|------------------------|
| Antigravity app / IDE | `~/.gemini/config/skills/` |
| Antigravity CLI (`agy`) | `~/.gemini/antigravity-cli/skills/` |

App / IDE:

```bash
mkdir -p ~/.gemini/config/skills
cp -R /path/to/agent-skills/deep-documentation ~/.gemini/config/skills/deep-documentation
cp -R /path/to/agent-skills/truthful-coder ~/.gemini/config/skills/truthful-coder
```

CLI:

```bash
mkdir -p ~/.gemini/antigravity-cli/skills
cp -R /path/to/agent-skills/deep-documentation ~/.gemini/antigravity-cli/skills/deep-documentation
cp -R /path/to/agent-skills/truthful-coder ~/.gemini/antigravity-cli/skills/truthful-coder
```

Use empty destinations, as with the shared project install. Start a new conversation and invoke `/deep-documentation` or `/truthful-coder`. In the IDE, inspect the active skills in the agent side panel's **Customizations** menu.

For older setups using `.agent/skills/`, use that directory in the shared project commands instead. Antigravity retains compatibility with that spelling; current installs should use `.agents/skills/`. The IDE also supports the legacy global path `~/.gemini/antigravity/skills/`. Install each skill in one location per scope to avoid duplicate entries.

Locations and invocation follow [Google's Agent skills documentation](https://antigravity.google/docs/skills), checked on 2026-10-15.

## Meta Muse Code

Muse Code uses `.agents/skills/<name>/SKILL.md` for project skills. From this checkout, check that both skills are visible:

```bash
muse skills list --source project --trust-workspace
muse skills inspect deep-documentation --source project --trust-workspace
muse skills inspect truthful-coder --source project --trust-workspace
```

The list should include `deep-documentation` and `truthful-coder` with paths under `.agents/skills/`. The `--trust-workspace` flag trusts the current workspace for that command only. An untrusted workspace skips project skills; in an interactive session, accept Muse's workspace trust prompt to load them. For another project, use the shared project install above.

To install personal copies for all projects:

```bash
muse skills validate /path/to/agent-skills/deep-documentation
muse skills validate /path/to/agent-skills/truthful-coder
muse skills install /path/to/agent-skills/deep-documentation --scope user
muse skills install /path/to/agent-skills/truthful-coder --scope user
muse skills list --source user
```

Muse installs personal skills under `$XDG_CONFIG_HOME/muse/skills/` when `XDG_CONFIG_HOME` is set, otherwise `~/.config/muse/skills/`. It also discovers personal skills from `~/.agents/skills/`. Use the canonical root folders as install sources.

In an interactive session, `/skills` opens the skill list, `/skills reload` rescans after changes, and `/deep-documentation` or `/truthful-coder` invokes a skill. `/skills diagnostics` helps diagnose missing skills.

The commands above were checked with Muse Code 1.4.7. See [Muse Code's Skills documentation](https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/) for discovery, trust, and activation details.

## Gemini CLI

Gemini CLI does not natively load `SKILL.md` files. The repo ships compatibility wrappers in [`.gemini/agents/`](../.gemini/agents/): each `<name>.md` file is a Gemini agent that, when invoked, locates and reads the matching canonical `SKILL.md` and follows it.

To use these:

1. Copy or symlink the wrapper files into your Gemini agent directory:
   ```bash
   cp /path/to/agent-skills/.gemini/agents/deep-documentation.md ~/.gemini/agents/
   cp /path/to/agent-skills/.gemini/agents/truthful-coder.md ~/.gemini/agents/
   ```
2. Make sure Gemini can read the canonical `SKILL.md`. The wrapper expects to find `deep-documentation/SKILL.md` (or `truthful-coder/SKILL.md`) somewhere readable — typically by launching Gemini from this repo, adding it to the workspace, or copying the canonical skill folder into the active project.

For optional per-agent overrides (e.g. `maxTurns`), see [`.gemini/settings.example.json`](../.gemini/settings.example.json).

## Direct use (any agent)

The root skill folders are self-contained. Any agent that can read a markdown file with YAML frontmatter can use them directly:

```bash
git clone https://github.com/adamdroberts/agent-skills.git
# point your agent at agent-skills/deep-documentation/SKILL.md or agent-skills/truthful-coder/SKILL.md
```

## Choosing a path

| If your agent is… | Use |
|-------------------|-----|
| Claude Code, multi-machine | Plugin marketplace (auto-update via git) |
| Claude Code, one project only | Project skills via `--add-dir` or symlink |
| Codex, multi-machine | Codex plugin marketplace |
| Codex, one checkout only | `.agents/skills/` (already wired) |
| Grok Build | [Grok marketplace and editor setup](#grok-build) |
| Google Antigravity, one workspace | `.agents/skills/` (already wired) |
| Google Antigravity, all workspaces | Copy into the global skill directory for the app / IDE or CLI |
| Meta Muse Code, one project | `.agents/skills/` in a trusted workspace (already wired) |
| Meta Muse Code, all projects | `muse skills install <canonical-folder> --scope user` |
| Gemini CLI | `.gemini/agents/` wrappers |
| Anything else | Read `<skill>/SKILL.md` directly |
