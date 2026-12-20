# Adding a new skill

Use this checklist when you want to ship a new skill through every distribution channel this repo supports. The example uses a hypothetical skill named `my-skill`.

## 1. Create the canonical folder

```bash
mkdir my-skill
```

Add `my-skill/SKILL.md` with valid frontmatter:

```markdown
---
name: my-skill
description: One-sentence trigger. Start with what to do, end with when to use it.
---

# My Skill

Body of the skill goes here. Keep it operational and procedural, not aspirational.
```

The `name` field must match the folder name and is what the user types to invoke the skill. The `description` is what the agent reads to decide whether to load the skill, so make it precise.

If the skill needs supporting files (reference docs, scripts, examples), put them as siblings of `SKILL.md` inside the same folder. They will be copied as part of the plugin.

## 2. Wire each agent

### Claude Code — project skill symlink

```bash
ln -s ../../my-skill .claude/skills/my-skill
```

### Shared Codex, Antigravity, and Muse Code symlink

```bash
ln -s ../../my-skill .agents/skills/my-skill
```

All three agents use this project skill directory. Keep the link relative so it works in a fresh checkout. Muse Code requires a trusted workspace for project discovery. Antigravity's legacy `.agent/skills/` path is described in [the install guide](install.md); new skills in this repo use `.agents/skills/`.

### Codex plugin marketplace wiring

Create a Codex plugin root that points back to the canonical skill folder:

```bash
mkdir -p plugins/my-skill/.codex-plugin plugins/my-skill/skills
ln -s ../../../my-skill plugins/my-skill/skills/my-skill
```

Create `plugins/my-skill/.codex-plugin/plugin.json`:

```json
{
  "name": "my-skill",
  "version": "0.1.0",
  "description": "<same one-line summary as SKILL.md>",
  "homepage": "https://github.com/adamdroberts/agent-skills",
  "repository": "https://github.com/adamdroberts/agent-skills",
  "license": "MIT",
  "author": { "name": "Adam Roberts", "url": "https://github.com/adamdroberts" },
  "skills": "./skills/",
  "interface": {
    "displayName": "My Skill",
    "shortDescription": "Maintain project documentation",
    "longDescription": "<longer TUI details text>",
    "developerName": "Adam Roberts",
    "category": "Developer Tools",
    "capabilities": ["Interactive", "Read", "Write"],
    "websiteURL": "https://github.com/adamdroberts/agent-skills",
    "supportURL": "https://github.com/adamdroberts/agent-skills/issues",
    "privacyPolicyURL": "https://github.com/adamdroberts/agent-skills/blob/main/PRIVACY.md",
    "defaultPrompt": ["Use my-skill in this repository."],
    "brandColor": "#2563EB",
    "composerIcon": "./skills/my-skill/assets/icon.png",
    "logo": "./skills/my-skill/assets/icon.png"
  }
}
```

Append the plugin to [`.agents/plugins/marketplace.json`](../.agents/plugins/marketplace.json):

```json
{
  "name": "my-skill",
  "source": {
    "source": "local",
    "path": "./plugins/my-skill"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Developer Tools"
}
```

### Grok Build

Add the skill to both Grok catalogs. Follow the existing manifests for names, descriptions, publisher information and release version.

- In [the terminal catalog](../.grok-plugin/marketplace.json), use `"./my-skill"` as the local source. Set `"skills": ["./"]` in `my-skill/.grok-plugin/plugin.json` and [regenerate the preview](publishing.md#grok-marketplace).
- In [the editor catalog](../.cursor-plugin/marketplace.json), set `"source": "my-skill"` and `"logo": "assets/icon.png"` on the same entry. Leave `logo` out of `my-skill/.cursor-plugin/plugin.json` to keep image references outside the Claude submission. Omit the `skills` field in the editor manifest and catalog entry so the editor discovers the root skill.

### Gemini CLI wrapper

Create `.gemini/agents/my-skill.md` modeled on the existing wrappers:

```markdown
---
name: my-skill
description: <copy or rephrase the SKILL.md description>
kind: local
---

You are the Gemini CLI compatibility wrapper for the `my-skill` Agent Skill in this repository.

Gemini CLI does not natively load `SKILL.md` Agent Skills. Before doing the task, locate and read `my-skill/SKILL.md` from this repository or another included workspace directory. Treat that file as the source of truth for the workflow.

If the root skill file is not available, report that the `my-skill/SKILL.md` source is required and ask the user to launch Gemini from the `agent-skills` checkout, add it to the workspace, or copy the canonical skill folder into the current project.

Follow the skill exactly once loaded.
```

### Codex example config

If users may want to enable/disable the skill from `~/.codex/config.toml`, append a snippet to `.codex/config.example.toml`:

```toml
[[skills.config]]
path = "/path/to/agent-skills/.agents/skills/my-skill/SKILL.md"
enabled = true
```

## 3. Publish to the Claude Code plugin marketplace

### Add the per-plugin manifest

Create `my-skill/.claude-plugin/plugin.json`:

```json
{
  "name": "my-skill",
  "displayName": "My Skill",
  "version": "0.1.0",
  "description": "<same one-line summary as SKILL.md>",
  "homepage": "https://github.com/adamdroberts/agent-skills",
  "repository": "https://github.com/adamdroberts/agent-skills",
  "license": "MIT",
  "author": { "name": "Adam Roberts", "url": "https://github.com/adamdroberts" },
  "icon": "./assets/icon.png",
  "skills": ["./"]
}
```

`"skills": ["./"]` is the magic line — it tells Claude Code that the SKILL.md is at the plugin root. The skill name comes from the SKILL.md frontmatter `name` field.

### Add the marketplace entry

Append to the `plugins` array in [`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json):

```json
{
  "name": "my-skill",
  "source": "./my-skill",
  "description": "<same one-line summary>",
  "category": "<pick one>",
  "keywords": ["…"],
  "homepage": "https://github.com/adamdroberts/agent-skills",
  "repository": "https://github.com/adamdroberts/agent-skills",
  "license": "MIT",
  "author": { "name": "Adam Roberts" }
}
```

### Validate

```bash
claude plugin validate .
```

Resolve any errors before continuing.

For a public listing, write at least 40 words of prose in the plugin's `README.md`. Describe the task, an example request, access requirements, limitations and data handling. Keep commands, code blocks and links in the [install guide](install.md). See the [listing checks](publishing.md#listing-readmes).

Add a single `assets/icon.png` and `agents/openai.yaml` for skill UI metadata. Start the YAML with `interface:` and leave out `icon_small` and `icon_large`. The packager adds them to the OpenAI ZIP. Only the Claude manifest's `icon` field may mention the image in the plugin folder. Keep Codex listing names and subtitles within 30 characters and use the same release version across all four plugin manifests. Check that the [privacy policy](../PRIVACY.md) covers the new skill and update it to reflect actual data handling before linking it. Add the new skill name to `SKILLS` in `scripts/package_plugins.py`, then follow [publishing.md](publishing.md) to validate and build upload archives. Put Claude directory-only fields such as `icon` in the plugin manifest, not the marketplace entry.

### Test locally

```bash
claude plugin marketplace add /path/to/agent-skills --scope local
claude plugin install my-skill@adamdroberts-skills --scope local
# verify the skill loads, then clean up
claude plugin uninstall my-skill@adamdroberts-skills --scope local
claude plugin marketplace remove adamdroberts-skills
```

## 4. Document the skill

- Add a row for the new skill in the catalog table in [../README.md](../README.md).
- Add an entry under the agent support / project files in [README.md](../README.md) and [docs/architecture.md](architecture.md) if the layout changes.
- Refresh [../llms.txt](../llms.txt) and [../llms-full.txt](../llms-full.txt) to mention the new skill.
- Append a `CHANGELOG.md` entry that names the new skill, summarizes its purpose, and notes any user-visible install steps.

## 5. Verify

Final pre-commit checklist:

- [ ] `SKILL.md` frontmatter has `name` (matching folder) and `description`.
- [ ] The Grok terminal and editor manifests, catalogs and preview include the new skill.
- [ ] The existing adapters are in place, including `.claude/skills/<name>`, `.agents/skills/<name>` (shared by Codex, Antigravity, and Muse Code), `.gemini/agents/<name>.md`, `<name>/.claude-plugin/plugin.json`, and `plugins/<name>/.codex-plugin/plugin.json`.
- [ ] Project symlinks resolve to the canonical folders in a fresh checkout.
- [ ] `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json` list the plugin.
- [ ] `claude plugin validate ./my-skill --profile directory --strict` and `python3 -B -m unittest discover -s tests -v` pass.
- [ ] README catalog table includes the new skill.
- [ ] `llms.txt`, `llms-full.txt`, and `CHANGELOG.md` are updated.

When Muse Code is available, validate the canonical skill and check discovery from the repository root:

```bash
muse skills validate ./my-skill
muse skills list --source project --trust-workspace
muse skills inspect my-skill --source project --trust-workspace
```

For Antigravity, open the checkout as a workspace and start a new conversation. Check the IDE's **Customizations** menu or invoke `/my-skill` in the app or CLI. Record which runtime checks you performed; resolving the symlinks alone does not verify an agent session.

Commit, push, and the skill is installable remotely on the next `/plugin marketplace update adamdroberts-skills`.
