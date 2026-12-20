# Changelog

Append-only history of this repository. Entries are grouped by date.

## 2026-12-20

### Revised Claude directory listings for both plugins 0.1.4

- Replaced the commands and links in both plugin READMEs with plain-language examples, permissions, limitations and privacy information. Preserved the platform-specific instructions and links in the [install guide](docs/install.md).
- Added a release check and regression tests for the reported README pattern and the minimum listing length. Rebuilt the Claude and OpenAI packages and refreshed the Grok index. Hosted review remains pending.

### Fixed Claude directory image references in both plugins 0.1.3

- Preserved both original PNGs and left the Claude manifest as the only file in each plugin folder that references the icon. Moved Grok editor logos to the repository catalog and added the OpenAI skill icon paths during ZIP creation.
- Added a check for extra media and references across the full submitted folder. Verified that each previous reference triggers the check, that both updated plugin folders and Claude ZIPs pass strict local validation, and that the OpenAI ZIPs retain both icon fields. Hosted review remains pending.

### Prepared Deep Documentation and Truthful Coder 0.1.2

- Added the [no-data policy](PRIVACY.md) to both OpenAI packages and linked it from the listings. Updated subtitles and prompts to describe the tasks each skill guides.
- Added Grok terminal and editor catalogs, per-plugin metadata and the generated skill preview. Both read the original skill files. The packager checks version consistency and excludes Grok metadata from Claude and OpenAI ZIPs.
- Documented how to retry Claude's `LOCAL_CODE_NOT_CHECKED` and why the supported icon and listing links remain. See the [publishing guide](docs/publishing.md).
- Verified both source and packaged Claude manifests with strict directory checks, and checked Codex discovery from source and unpacked ZIPs. The Grok catalog and editor template validators passed. Hosted reviews and in-app Grok testing remain with the publisher.

## 2026-10-22

### Fixed — directory README asset references

- Removed redundant local icon embeds from both plugin READMEs to address the reported `UNREAD_ASSET_REFERENCED` review hold. Listing icons remain declared in the manifests; no code executes the PNGs.
- Preserved supported directory listing fields and repository adapter symlinks, and documented why their informational warnings do not require removal. Corrected the local validation commands to match the installed Claude Code CLI.
- Synchronized the publishing guide and LLM bundle with the Claude listing correction. Hosted directory validation and approval remain separate publisher steps.

### Changed — directory submission guidance

- Rechecked both Claude manifests against the current manifest reference and pre-submission checklist: `icon`, `documentationUrl`, and `supportUrl` are documented listing fields, the adapter symlinks sit outside both plugin folders, and `claude plugin validate --strict` passes for both plugins. No manifest change was needed.
- Documented in [docs/publishing.md](docs/publishing.md) that validating the repository root reports `plugins[0]`/`plugins[1]` findings and that the portal refuses a root submission with **Pick one plugin first**; each plugin folder is submitted on its own. Added the official result level for each report code.

## 2026-10-21

### Added — marketplace listing metadata and icons

- Added an original PNG icon, a directory listing README, and `agents/openai.yaml` UI metadata to each canonical skill folder. Skill instructions are unchanged.
- Updated Claude plugin and marketplace display metadata, publisher links, discovery keywords, and plugin-local directory icon/documentation/support fields.
- Updated Codex listings with public-submission-length subtitles, task descriptions and limitations, support links, and explicit composer/icon paths. Both marketplaces retain the existing plugin identifiers.
- Set both platforms' plugin manifests to `0.1.1`; future Claude releases now require a version bump instead of relying on a new commit SHA.
- Added `scripts/package_plugins.py` to generate self-contained Claude and OpenAI ZIPs using regular files, with build output ignored under `dist/`.
- Added [docs/publishing.md](docs/publishing.md) with directory submission instructions and icon provenance; refreshed the install, architecture, contribution, and LLM documentation. No directory submissions have been made.

## 2026-10-15

### Added — Antigravity and Muse Code setup

- Documented Google Antigravity and Meta Muse Code support through the existing `.agents/skills/` symlinks to the canonical skill folders. No new adapter format or skill-content changes are required.
- Expanded [docs/install.md](docs/install.md) with shared project installs, copy fallbacks, Antigravity's app / IDE and CLI global locations, legacy path guidance, and Muse Code validation, discovery, trust, and personal-install commands.
- Updated the README, documentation index, architecture diagram, contribution checklist, `llms.txt`, and `llms-full.txt` to cover both agents.
- Verification: Muse Code 1.4.7 validated both skills without diagnostics and discovered both existing repository links. Project discovery and inspection passed with symlinks and copies in temporary workspaces; personal installation and discovery passed in a temporary configuration. Antigravity paths were checked against Google's current documentation; interactive Antigravity skill loading was not exercised.

## 2026-05-02

### Added — Codex plugin marketplace

- Added a Codex-native marketplace catalog at [.agents/plugins/marketplace.json](.agents/plugins/marketplace.json).
- Added Codex plugin manifests at [plugins/deep-documentation/.codex-plugin/plugin.json](plugins/deep-documentation/.codex-plugin/plugin.json) and [plugins/truthful-coder/.codex-plugin/plugin.json](plugins/truthful-coder/.codex-plugin/plugin.json), each using Codex's string-valued `"skills": "./skills/"` manifest shape.
- Added per-plugin `skills/` symlinks back to the canonical root skill folders so Codex plugin installs and repository skill discovery share the same `SKILL.md` source.
- Why it matters: Codex no longer has to parse Claude Code's array-valued `"skills": ["./"]` plugin manifests, which was causing `plugin/read failed` in the TUI.

### Added — deep documentation pass

- Added `docs/` with: index ([docs/README.md](docs/README.md)), per-agent install guide ([docs/install.md](docs/install.md)), architecture page with Mermaid diagram ([docs/architecture.md](docs/architecture.md)), and contribution guide for adding new skills end-to-end ([docs/contributing.md](docs/contributing.md)).
- Added [llms.txt](llms.txt) and [llms-full.txt](llms-full.txt) so LLM agents can discover and ingest the documentation set without traversing the tree.
- Added this `CHANGELOG.md`.
- Polished [README.md](README.md) to link to the new documentation set and tighten the install snippets.

### Added — Claude Code plugin marketplace

- Published the repo as a Claude Code plugin marketplace named `adamdroberts-skills` ([.claude-plugin/marketplace.json](.claude-plugin/marketplace.json)). The literal `agent-skills` name is reserved by Anthropic and could not be used.
- Added per-skill plugin manifests at [deep-documentation/.claude-plugin/plugin.json](deep-documentation/.claude-plugin/plugin.json) and [truthful-coder/.claude-plugin/plugin.json](truthful-coder/.claude-plugin/plugin.json), each declaring `"skills": ["./"]` so the existing root-level `SKILL.md` files are loaded directly without restructuring.
- Why it matters: skills are now installable remotely with `/plugin marketplace add adamdroberts/agent-skills` and `/plugin install <skill>@adamdroberts-skills`. No `version` field is set, so every commit on `main` is a new version and `/plugin marketplace update` will pick it up.
- Verification: `claude plugin validate .` passes; both plugins were installed locally end-to-end and `SKILL.md` was confirmed at the cached plugin root, then the test install was rolled back.

### Added — agent integration adapters committed

- Committed the per-agent integration directories that the README had been referencing: `.agents/skills/` and `.claude/skills/` (symlinks to canonical root skill folders), `.gemini/agents/` (compatibility wrappers because Gemini does not natively load `SKILL.md`), `.codex/config.example.toml`, `.gemini/settings.example.json`, and [.claude/README.md](.claude/README.md).
- Added `.gitignore` to keep `.claude/settings.local.json` out of version control.

## 2026-04-14

### Added

- Reorganized the README to introduce the skill catalog and per-agent support sections.
- Added the canonical `deep-documentation` skill at [deep-documentation/SKILL.md](deep-documentation/SKILL.md): create and maintain serious repository documentation across READMEs, browsable docs, API references, `llms.txt`, `llms-full.txt`, changelogs, and repo-local agent skills.

## 2026-02-22

### Added

- Initial commit and project description in the README.
- Added the canonical `truthful-coder` skill at [truthful-coder/SKILL.md](truthful-coder/SKILL.md): enforces strict change transparency for code, notebook, config, and command edits so every delta is disclosed.
