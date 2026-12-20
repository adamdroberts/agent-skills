# Architecture

The repo follows a **canonical-folder + adapter** pattern so every supported agent loads the same source of truth.

## Folder layout

```
agent-skills/
├── README.md                           project overview + skill catalog
├── CHANGELOG.md                        append-only history
├── PRIVACY.md                          shared no-data policy
├── LICENSE
├── llms.txt                            concise LLM index
├── llms-full.txt                       bundled docs for ingestion
│
├── docs/                               browsable documentation
│   ├── README.md                       this index
│   ├── install.md                      per-agent install guide
│   ├── architecture.md                 (this page)
│   ├── contributing.md                 how to add a new skill
│   └── publishing.md                   directory submissions + icon provenance
│
├── deep-documentation/                 ← canonical skill folder
│   ├── SKILL.md                        ← source of truth
│   ├── README.md                       directory listing and usage
│   ├── agents/openai.yaml              skill UI metadata
│   ├── assets/icon.png                 shared marketplace icon
│   ├── .claude-plugin/plugin.json      Claude Code plugin manifest
│   ├── .grok-plugin/plugin.json        Grok terminal manifest
│   └── .cursor-plugin/plugin.json      Grok Build editor manifest
│
├── truthful-coder/                     ← canonical skill folder
│   ├── SKILL.md                        ← source of truth
│   ├── README.md                       directory listing and usage
│   ├── agents/openai.yaml              skill UI metadata
│   ├── assets/icon.png                 shared marketplace icon
│   ├── .claude-plugin/plugin.json      Claude Code plugin manifest
│   ├── .grok-plugin/plugin.json        Grok terminal manifest
│   └── .cursor-plugin/plugin.json      Grok Build editor manifest
│
├── .grok-plugin/
│   ├── marketplace.json                Grok terminal catalog
│   └── plugin-index.json               generated preview of plugin components
├── .cursor-plugin/
│   └── marketplace.json                Grok Build editor catalog
│
├── .claude-plugin/
│   └── marketplace.json                marketplace catalog (`adamdroberts-skills`)
│
├── .claude/
│   ├── README.md                       Claude Code-specific notes
│   └── skills/                         project-skill adapters
│       ├── deep-documentation -> ../../deep-documentation
│       └── truthful-coder    -> ../../truthful-coder
│
├── .agents/
│   ├── plugins/
│   │   └── marketplace.json            Codex plugin marketplace catalog
│   └── skills/                         shared Codex / Antigravity / Muse Code adapters
│       ├── deep-documentation -> ../../deep-documentation
│       └── truthful-coder    -> ../../truthful-coder
│
├── plugins/                            Codex plugin roots
│   ├── deep-documentation/
│   │   ├── .codex-plugin/plugin.json
│   │   └── skills/deep-documentation -> ../../../deep-documentation
│   └── truthful-coder/
│       ├── .codex-plugin/plugin.json
│       └── skills/truthful-coder -> ../../../truthful-coder
│
├── tests/test_plugins.py               catalog and ZIP checks
├── scripts/package_plugins.py          builds regular-file upload ZIPs
├── dist/                               generated ZIPs (gitignored)
│
├── .gemini/
│   ├── agents/                         Gemini wrappers (NOT symlinks)
│   │   ├── deep-documentation.md       reads canonical SKILL.md at runtime
│   │   └── truthful-coder.md
│   └── settings.example.json           optional Gemini agent overrides
│
└── .codex/
    └── config.example.toml             optional per-skill Codex config
```

## How distribution works

The repo provides **adapters** that point back at the canonical root folders. Codex, Google Antigravity, and Meta Muse Code share `.agents/skills/`; Claude Code and the Gemini CLI wrappers use their own locations.

```mermaid
flowchart LR
    subgraph Canonical["Canonical source of truth"]
        DD["deep-documentation/SKILL.md"]
        TC["truthful-coder/SKILL.md"]
    end

    subgraph CCProj["Claude Code (project)"]
        CCP[".claude/skills/&lt;name&gt;<br/>(symlink)"]
    end

    subgraph CCMkt["Claude Code (marketplace)"]
        MKT[".claude-plugin/<br/>marketplace.json"]
        PLG["&lt;name&gt;/.claude-plugin/<br/>plugin.json<br/>skills: ['./']"]
    end

    subgraph Shared["Codex / Antigravity / Muse Code"]
        CDXR[".agents/skills/&lt;name&gt;<br/>(shared repo symlink)"]
    end

    subgraph Codex["Codex marketplace"]
        CDXM[".agents/plugins/<br/>marketplace.json"]
        CDXP["plugins/&lt;name&gt;/.codex-plugin/<br/>plugin.json<br/>skills: './skills/'"]
    end

    subgraph Grok["Grok Build"]
        CLI[".grok-plugin/ terminal catalog"]
        Editor[".cursor-plugin/ editor catalog"]
    end

    subgraph Gemini["Gemini CLI"]
        GEM[".gemini/agents/&lt;name&gt;.md<br/>(wrapper, reads SKILL.md)"]
    end

    DD --> CCP
    TC --> CCP
    DD --> PLG
    TC --> PLG
    PLG --> MKT
    DD --> CDXR
    TC --> CDXR
    DD --> CDXP
    TC --> CDXP
    CDXP --> CDXM
    DD --> CLI
    TC --> CLI
    DD --> Editor
    TC --> Editor
    DD -.reads at runtime.-> GEM
    TC -.reads at runtime.-> GEM
```

## Why the adapters differ

| Agent | Adapter type | Reason |
|-------|--------------|--------|
| Claude Code (project) | Symlink | Claude Code resolves `.claude/skills/<name>/SKILL.md` and follows symlinks transparently. |
| Claude Code (marketplace) | Plugin manifests | The marketplace catalog references each canonical folder as a plugin source. Each plugin's `plugin.json` sets `"skills": ["./"]` so the SKILL.md at the plugin root is loaded directly, with the skill name coming from the SKILL.md frontmatter. |
| Codex (plugin marketplace) | Codex plugin manifests | Codex reads `.agents/plugins/marketplace.json` and per-plugin `.codex-plugin/plugin.json` manifests. Its `skills` field is a string path, so each Codex plugin root exposes `./skills/` as a symlink back to the canonical folder. |
| Codex (repository skills) | Symlink | Codex discovers skills under `.agents/skills/` and follows symlinks. |
| Grok Build | Two manifests per skill | The terminal reads `.grok-plugin/plugin.json` with an explicit root skill path. The editor reads `.cursor-plugin/plugin.json` and discovers the root skill automatically. |
| Google Antigravity | Shared symlink | The app, CLI, and IDE use `.agents/skills/` for workspace skills. The existing canonical-folder links provide this layout; copies can be used where symlinks are unavailable. |
| Meta Muse Code | Shared symlink | Muse Code discovers `.agents/skills/` in trusted workspaces. Local discovery was verified with Muse Code 1.4.7. Personal installs can copy the canonical folder with `muse skills install`. |
| Gemini CLI | Markdown wrapper | Gemini does not natively load `SKILL.md` files, so the wrapper is a Gemini agent that locates and reads the canonical `SKILL.md` at runtime and treats it as authoritative. |

The Gemini wrappers have their own agent frontmatter and read the canonical skill at runtime. The shared and Claude Code project adapters resolve directly to the root folders. Environments without symlink support need copies of those folders; see [the install guide](install.md) for current Antigravity and Muse Code locations and verification commands.

## Plugin marketplace internals

Two design choices shape the Claude Code plugin layout:

1. **Plugin per skill**, not one bundled plugin. Lets users install only the skills they want (`/plugin install truthful-coder@adamdroberts-skills`).
2. **Plugin root === canonical skill folder**, not a separate `plugins/` directory. The `plugin.json` lives next to the existing `SKILL.md` and uses the special `skills: ["./"]` form documented in the [Claude Code plugins reference](https://code.claude.com/docs/en/plugins-reference) — that form means "the SKILL.md sits at the plugin root; load it directly". This avoids restructuring the canonical content into `skills/<name>/SKILL.md` subdirectories.

When Claude Code installs a plugin, it copies the plugin's directory into `~/.claude/plugins/cache/<marketplace>/<plugin>/<sha>/`. Because the canonical folder *is* the plugin root, the entire skill (SKILL.md plus any sibling assets) is copied as a self-contained unit. There are no out-of-plugin symlinks to break.

The marketplace name is `adamdroberts-skills`; the literal `agent-skills` is on Anthropic's reserved-names list.

Codex plugin metadata is separate because Codex uses a different manifest shape. The Codex marketplace lives at `.agents/plugins/marketplace.json`; entries point to `plugins/<name>`, and each plugin manifest lives under `plugins/<name>/.codex-plugin/plugin.json`. The Codex manifest uses `"skills": "./skills/"`, a string path, with `plugins/<name>/skills/<name>` symlinked to the canonical root folder. Keeping the Codex manifests separate avoids making Claude Code parse Codex metadata or Codex parse Claude's array-valued `skills` field.

## Versioning

Each plugin uses version `0.1.3` across Claude, Codex and the two Grok formats. Increment all four manifests for a skill when releasing changed skill content, metadata or assets. Regenerate [Grok's component index](publishing.md#grok-marketplace) with the new version. The Claude marketplace catalog omits duplicate version fields so the per-plugin manifest remains authoritative. Earlier Claude releases omitted versions and used the git commit SHA; versioned releases require an explicit bump for users to receive updates.

## Directory upload packages

Claude directory submissions point directly at the canonical skill folders, which contain regular files and their own README, manifest, and icon. Only the Claude manifest names the PNG inside a submitted folder. The Grok editor catalog and Codex plugin manifests reference that image from outside the folder. The packager inserts the two skill icon paths into the OpenAI ZIP's copy of `agents/openai.yaml`. The repository's existing Codex adapters continue to use symlinks during development.

`scripts/package_plugins.py` builds one Claude ZIP and one OpenAI ZIP per skill into ignored `dist/`. It reads the canonical files directly, embeds the repository license, and writes regular ZIP entries with stable timestamps and permissions. OpenAI archives include `PRIVACY.md`, the skill under `skills/<name>/` and the Codex manifest at `.codex-plugin/plugin.json`. Both ZIP formats omit the Grok manifests. Grok reads the repository directly. See [publishing.md](publishing.md).

## What canonical means here

The root skill folders are the *only* place skill content is edited. All other entries — `.claude/skills/<name>`, the shared `.agents/skills/<name>` adapters for Codex, Antigravity, and Muse Code, the Codex plugin `skills/` links, and the plugin manifests — point back at them. If your environment cannot follow symlinks, copy the canonical folder into place rather than editing a copy somewhere else.
