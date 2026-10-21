# Publishing the skills

Both skills ship as separate plugins. The repository marketplace is already configured; a public directory listing is a separate submission. Submission routes were checked on 2026-10-21; the local validation guidance and directory warning notes were updated on 2026-10-22. Preparing these files does not publish or approve a listing.

## Build the upload files

From the repository root, run:

```bash
python3 scripts/package_plugins.py
```

Python 3 and its standard library are sufficient. The script's `ROOT` constant locates the repository, `SKILLS` selects the two packages, and `--output-dir` controls where generated ZIPs are written (default: ignored `dist/`). Rerunning replaces ZIPs with matching names. Both platform manifests must have the same release version.

| Skill | Claude archive | OpenAI archive |
|-------|----------------|----------------|
| Deep Documentation | `dist/deep-documentation-claude-0.1.1.zip` | `dist/deep-documentation-openai-0.1.1.zip` |
| Truthful Coder | `dist/truthful-coder-claude-0.1.1.zip` | `dist/truthful-coder-openai-0.1.1.zip` |

The archives contain regular files, the MIT license, and the referenced icons. OpenAI archives contain `.codex-plugin/plugin.json` plus `skills/<name>/SKILL.md` and its supporting files. The script reads the canonical folders directly so an upload never depends on the repository's Codex symlinks. Claude ZIPs preserve each canonical plugin root for manual archive distribution; the public Claude directory uses the GitHub paths below.

## Claude directory

After committing and pushing the prepared files, open the [Claude developer portal](https://claude.ai/directory/manage). Create a **Plugin bundle** submission for each row:

| Repository | Plugin path | Display name |
|------------|-------------|--------------|
| `adamdroberts/agent-skills` | `deep-documentation` | Deep Documentation |
| `adamdroberts/agent-skills` | `truthful-coder` | Truthful Coder |

Leave the branch field empty to follow the default branch, or select your release branch/tag. Validate the selected commit, review the imported listing, complete the account-specific data-handling and contact fields, and submit. The portal requires a supported paid plan and a connected GitHub account with push access; publication requires a public repository. Follow [Anthropic's submission guide](https://claude.com/docs/plugins/submit).

Enter the plugin path for every submission. A validation run against the repository root reads `.claude-plugin/marketplace.json`, reports findings under `plugins[0]` and `plugins[1]`, and the portal refuses **Submit for review** with **Pick one plugin first**, because the directory accepts one plugin folder per submission ([pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist#repository-and-folder-layout)). The root marketplace stays for `/plugin marketplace add` installs and is not itself submitted.

The plugin-local READMEs supply listing descriptions, and the manifests supply names, icons, publisher details, documentation links, and support links. The directory reads `icon` from the plugin manifest; do not add it to the marketplace entry. See the [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference#directory-listing-fields).

### Directory validation warnings

The directory report supplied on 2026-10-22 flagged the redundant image embeds in both plugin READMEs as `UNREAD_ASSET_REFERENCED`. The READMEs no longer embed the local PNGs; the manifests still reference them for listing icons. Neither plugin runs an image through a shell or interpreter.

| Report code | Result | Handling in this repository |
|-------------|--------|-----------------------------|
| `UNREAD_ASSET_REFERENCED` | Policy hold | Removed the two README image embeds that triggered the review hold. Revalidate the updated commit in the directory to confirm its result. |
| `UNKNOWN_KEY` / `UNKNOWN_KEY_CROSS_TOOL` | Note | Keep `documentationUrl`, `supportUrl`, and `icon`: the [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference#directory-listing-fields) documents them as directory listing fields that Claude Code ignores at load time. Removing them would drop the listing's icon and links. |
| `ARCHIVE_SYMLINK_SKIPPED` | Warning | The reported links are repository adapters outside both Claude plugin roots, and neither `plugin.json` points at them. The checklist blocks a symbolic link only where the plugin loads it. Claude loads regular files from the canonical folders; OpenAI upload ZIPs contain real copies of the skills. Preserve the links used by other local installation paths. |
| `ASSETS_PASSED_UNREAD` | Note | The PNGs are listing assets, not executable components. Keep the images for the directory and skill UI. |

Only findings marked **Blocking** stop a submission. The 2026-10-22 report contained none, so the per-plugin submissions above can proceed against commit `a06ced7` or later.

These notes explain this report; they do not replace review of new findings or establish directory approval.

## OpenAI directory

OpenAI has a shared plugin directory for ChatGPT and Codex. In [OpenAI Plugins](https://platform.openai.com/plugins), select the owning organization/project and verified developer identity, then upload each `*-openai-0.1.1.zip` as its own plugin. These are skills-only packages with no MCP server or account connection.

Review metadata and skill scan findings, correct any issues in this repository, rebuild, and upload again. Submit the draft for review and publish after approval. The portal may require identity verification or account permissions. See the [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission). Account attestations and portal checks remain the publisher's steps.

The Codex manifests include listing names and subtitles of at most 30 characters, task descriptions with limitations, and both `composerIcon` and `logo`. The same PNG serves both icon roles. The skills' `agents/openai.yaml` files separately configure skill names, descriptions, default prompts, and icons. No new invocation policy is set.

## Validate and release

```bash
claude plugin validate . --strict
claude plugin validate ./deep-documentation --strict
claude plugin validate ./truthful-coder --strict
python3 scripts/package_plugins.py
```

These local manifest checks use Claude Code 2.1.304, whose validator does not offer `--profile directory`. The CLI accepts the directory listing fields without warnings. The hosted directory performs additional checks, including the asset-reference and archive-link checks above; rerun it against the updated commit. Local validation cannot establish directory approval. Before submitting, test the skills in a clean host session with a disposable repository and confirm the starter prompts and asset references work.

Both skills now use version `0.1.1` in their Claude and Codex manifests. Increase both versions for each skill you release, rebuild the archives, and use the corresponding new filenames. Claude installs previously used commit-based versions; manifest versions must now change for users to receive a release. Keep plugin names stable.

## Icon assets and provenance

| Skill | Canonical image | Design |
|-------|-----------------|--------|
| Deep Documentation | [icon.png](../deep-documentation/assets/icon.png) | White layered open book on blue |
| Truthful Coder | [icon.png](../truthful-coder/assets/icon.png) | White code brackets and check mark on teal |

Both images were created with the built-in image generation tool for this repository. The actual outputs are square 1254 × 1254 PNGs, each below 5 MiB, copied without modification into the canonical asset folders. Originals remain in the image tool's generated-image cache. No external brand marks or stock assets were used. The prompts requested 1024 × 1024; the tool returned 1254 × 1254.

Final generation prompts:

**Deep Documentation**

> Use case: logo-brand. Asset type: square plugin marketplace icon for the software skill Deep Documentation. Create a refined flat geometric app icon: a white open book with layered page edges and a strong central spine, suggesting comprehensive organised repository documentation. Center the single bold symbol on a solid royal blue #2563EB full-bleed square background. Use simple thick shapes that remain clear at 48 pixels. Balanced generous margins, crisp edges, premium restrained developer-tool identity. Front-on, no perspective, no letters, no typography, no watermark, no border, no extra objects. Output square 1024 by 1024.

**Truthful Coder**

> Use case: logo-brand. Asset type: square plugin marketplace icon for the software skill Truthful Coder. Create a refined flat geometric app icon: two white code angle brackets framing a bold white check mark, signifying transparent coding and disclosed changes. Center the single balanced symbol on a solid deep teal #0F766E full-bleed square background. Use simple thick shapes that remain clear at 48 pixels. Balanced generous margins, crisp edges, premium restrained developer-tool identity. Front-on, no perspective, no letters, no typography, no watermark, no border, no extra objects. Output square 1024 by 1024.

