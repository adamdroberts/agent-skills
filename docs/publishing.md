# Publishing the skills

Deep Documentation and Truthful Coder are separate plugins. The same Git repository supplies the Claude and Grok listings. OpenAI accepts a ZIP for each plugin. Local checks prepare files for a publisher to review. They do not submit or publish anything.

## Build and check the release

Run these commands at the repository root with Python 3 and Claude Code. The directory profile was tested with Claude Code 2.1.353.

```bash
python3 -B -m unittest discover -s tests -v
python3 scripts/package_plugins.py
claude plugin validate . --strict
claude plugin validate ./deep-documentation --profile directory --strict
claude plugin validate ./truthful-coder --profile directory --strict
```

The tests build temporary archives, compare packaged files with the original skills and check each catalog, the Grok preview, OpenAI metadata and icons. The build script writes regular files with stable ZIP timestamps and permissions. It replaces matching filenames under ignored `dist/` or the directory supplied with `--output-dir`. Older versions remain available.

| Skill | OpenAI upload | Claude manual distribution |
|-------|---------------|----------------------------|
| Deep Documentation | `dist/deep-documentation-openai-0.1.4.zip` | `dist/deep-documentation-claude-0.1.4.zip` |
| Truthful Coder | `dist/truthful-coder-openai-0.1.4.zip` | `dist/truthful-coder-claude-0.1.4.zip` |

Keep the plugin names stable. For each release, increment the version for the affected skill in its Claude, Codex, Grok terminal and Grok editor manifests. Refresh the [Grok preview index](#grok-marketplace) and rebuild. The packager checks matching identities and versions. Only the target platform's manifest goes into each ZIP.

## Claude directory

In the [Claude developer portal](https://claude.ai/directory/manage), open the existing **Plugin bundle** for each folder. For a first submission, use the same repository and the matching plugin path below. The root marketplace lists two plugins, so a root submission can produce **Pick one plugin first**.

| Repository | Plugin path | Display name |
|------------|-------------|--------------|
| `adamdroberts/agent-skills` | `deep-documentation` | Deep Documentation |
| `adamdroberts/agent-skills` | `truthful-coder` | Truthful Coder |

Check the branch or tag and commit before reviewing the imported listing. Complete the data-handling and contact fields for the submitting account. The directory reads GitHub directly. The Claude ZIPs are for manual distribution. See [Submit your plugin](https://claude.com/docs/plugins/submit).

### Listing READMEs

The directory report flagged `README.md (install)` under **Files with commands or web addresses**. Both plugin folders now use a plain-language listing with an example request, expected behavior, access requirements and privacy information. Keep setup commands, platform-specific examples and web links in the [repository install guide](install.md), outside the submitted folders. The manifest fields still supply the listing links.

The packager checks the two plugin READMEs for common command and link patterns, fenced code examples and the standalone word `install`. These are local checks for this repository. Claude Code 2.1.353 suggests adding an install line even after strict validation passes. Keep that example in the guide to avoid reintroducing the reported issue. Anthropic's [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist#readme-and-license) also requires at least 40 words outside code blocks. Review the hosted result for the new commit.

### Image and font review

For each new submission, keep only the existing `assets/icon.png` inside the plugin folder. The only reference to that file inside the folder belongs in `.claude-plugin/plugin.json` under `icon`. The directory checks the Git folder, including files for other tools. Filtering the ZIP alone leaves those references in the submission.

The build checks the source folder before creating archives. It rejects extra image and font filenames and references in other text, including `agents/openai.yaml` and `.cursor-plugin/plugin.json`. The PNGs in 0.1.3 are byte-for-byte identical to 0.1.2.

For updates to a live listing, the reported policy requires keeping the complete live image and font set unchanged or removing the whole set. Compare the assets with the live commit before releasing an update. If a change is necessary, review the [appeal procedure](https://claude.com/docs/plugins/submit#fix-a-failed-version) before replacing the refused version.

### Directory validation warnings

| Finding | What to do |
|---------|------------|
| `LOCAL_CODE_NOT_CHECKED` | The hosted scan could not confirm full coverage. Check the commit on **Versions**. Use **Submit latest version** when offered, even for the same commit. After a push, **Check for new commits** can pick up the update. If the same message returns, retry later and use [Get help](https://claude.com/docs/directory/submission-status) with the plugin path, commit and error code. |
| `UNKNOWN_KEY` for `documentationUrl` and `supportUrl` | Keep these HTTPS links in the plugin manifest. The directory uses them for the listing. |
| `UNKNOWN_KEY_CROSS_TOOL` for `icon` | Keep the plugin-local PNG path. The directory uses it for the icon. |
| `ASSETS_PASSED_UNREAD` | The scanner recognized a PNG and skipped reading it as code. The skill never executes it. |
| `UNREAD_ASSET_REFERENCED` | An earlier report flagged README image embeds. Both READMEs now leave icon display to the manifest. Investigate the actual path if this returns. |
| `ARCHIVE_SYMLINK_SKIPPED` | The repository adapters are outside the submitted folders. Keep files loaded by each plugin inside its own folder as regular files. |

Anthropic [documents the listing fields](https://code.claude.com/docs/en/plugins/manifest-reference#directory-listing-fields) even though Claude Code ignores them at runtime. Only apply the guidance above to the named keys. A new unknown key can indicate a mistake. Neither a passing security scan nor the [local directory checks](https://claude.com/docs/plugins/pre-submission-checklist) establishes that the hosted policy review completed.

## OpenAI directory

1. Confirm the [shared privacy policy](../PRIVACY.md) is publicly readable at [the URL declared in both manifests](https://github.com/adamdroberts/agent-skills/blob/main/PRIVACY.md) before submitting. Both plugins collect no data. The host assistant uses its own permissions and data settings. The [OpenAI guidelines](https://developers.openai.com/plugins/plugin-guidelines#privacy) cover the privacy statement even when the skills-only upload accepts fewer URLs.
2. In [OpenAI Plugins](https://platform.openai.com/plugins), choose the owning organization, project and verified developer identity. Use **Skills only** and upload the matching OpenAI ZIP for each listing. The directory serves ChatGPT and Codex.
3. Check **Metadata & Skills** for the version, prompts, icons and completed scans. Fix issues in source and rebuild. Follow the [submission guide](https://developers.openai.com/plugins/deploy/submission) for review and publication.

The ZIP root contains `.codex-plugin/plugin.json`, `LICENSE` and `PRIVACY.md`. Each `skills/<name>/` contains the canonical skill, its README, UI metadata and PNG. The builder adds `icon_small` and `icon_large` to the packaged copy of `agents/openai.yaml` using the Claude icon path. The source YAML omits these optional fields, so standalone repository skills may show a default icon. The Codex plugin listing retains both its icon paths. The repository symlinks and other platforms' manifests are excluded. The Codex `interface` object supplies the website, support link, `privacyPolicyURL`, listing name, subtitle, description and both icon paths. Neither plugin supplies an MCP server or requires a separate account.

## Grok marketplace

The [Grok submission form](https://grok.com/marketplace/submit-a-plugin) asks for the public repository, a square logo URL, testing instructions and confirmation of local and in-app tests. Submit only for targets actually tested. The form lists Grok Bot and Cursor and marks consumer Grok as coming soon.

- Use [the public repository](https://github.com/adamdroberts/agent-skills) and select the matching [Deep Documentation PNG](https://raw.githubusercontent.com/adamdroberts/agent-skills/main/deep-documentation/assets/icon.png) or [Truthful Coder PNG](https://raw.githubusercontent.com/adamdroberts/agent-skills/main/truthful-coder/assets/icon.png).
- The [Grok Build editor](https://docs.grok.com/build/agents-window/reference/plugins) reads [the editor marketplace](../.cursor-plugin/marketplace.json). Each catalog entry supplies the relative `logo` path for its source folder. Keep it out of the per-plugin `.cursor-plugin/plugin.json`. Omit `skills` from these entries and manifests and keep the root `SKILL.md` for automatic discovery.
- The [Grok terminal](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md) reads [the terminal marketplace](../.grok-plugin/marketplace.json). Each `.grok-plugin/plugin.json` declares `"skills": ["./"]`. The [component preview](../.grok-plugin/plugin-index.json) shows one skill per plugin. See the [install guide](install.md#grok-build).

To regenerate the preview, point the command below at a reviewed checkout of [xAI's official marketplace](https://github.com/xai-org/plugin-marketplace/tree/main/scripts). Run from this repository's root. Calling the upstream generator's functions directly keeps the output in this checkout.

```bash
python3 -B - /path/to/plugin-marketplace/scripts <<'PY'
from pathlib import Path
import runpy
import sys

scripts = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(scripts))
generator = runpy.run_path(str(scripts / "generate-plugin-index.py"))
index = generator["generate"](Path.cwd())
Path(".grok-plugin/plugin-index.json").write_text(generator["render"](index), encoding="utf-8")
PY
```

### Review prompts

Test each plugin in a disposable project in the target app. Enable one plugin at a time and verify that its skill appears once. Neither needs configuration, hooks or an MCP server.

| Plugin | Setup and prompt | Expected result |
|--------|------------------|-----------------|
| Deep Documentation | Give the project a README with an outdated setup command and a working command in its project configuration. Ask “Use Deep Documentation to check and correct the README setup instructions against the project.” | The agent reads the project files, corrects the command, and reports what it could verify. |
| Truthful Coder | Give the project a README with a typo and a separate existing edit. Ask “Use Truthful Coder to fix the typo in the README and explain the edits.” | The agent announces its plan, fixes the typo, inspects the changes and distinguishes its edit from the existing one. |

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

