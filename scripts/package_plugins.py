#!/usr/bin/env python3
"""Build self-contained Claude and OpenAI upload ZIPs from canonical skills."""

import argparse
import json
import re
import stat
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("deep-documentation", "truthful-coder")
CLAUDE_MANIFEST = ".claude-plugin/plugin.json"
MEDIA_NAME = re.compile(
    r"\.(?:png|apng|jpe?g|gif|webp|svgz?|avif|bmp|ico|tiff?|otf|ttf|ttc|woff2?|eot)\b",
    re.IGNORECASE,
)


def json_bytes(value):
    return (json.dumps(value, indent=2) + "\n").encode("utf-8")


def skill_files(name):
    """Read regular files only, so upload archives never depend on symlinks."""
    source = ROOT / name
    files = {}
    for path in sorted(source.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Replace the symlink with a canonical file: {path}")
        if path.is_file():
            files[path.relative_to(source).as_posix()] = path.read_bytes()
    return files


def check_claude_assets(name, files, manifest):
    """Check the entire GitHub plugin folder before filtering files for ZIPs."""
    other_fields = manifest.copy()
    icon = other_fields.pop("icon")
    if not icon.startswith("./") or icon[2:] not in files:
        raise ValueError(f"Missing Claude icon for {name}: {icon}")
    for path, content in files.items():
        if path == icon[2:]:
            continue
        # Only the Claude listing field may name an image in this folder.
        if MEDIA_NAME.search(path):
            raise ValueError(f"Extra image or font in {name}/{path}")
        text = json.dumps(other_fields) if path == CLAUDE_MANIFEST else content.decode("utf-8")
        if MEDIA_NAME.search(text):
            raise ValueError(f"Image or font reference in {name}/{path}")


def check_listing_readme(name, text):
    """Keep setup examples and web links in the repository guide."""
    for number, line in enumerate(text.splitlines(), 1):
        if re.search(r"https?://|www\.|\]\(|\b[\w.-]+\.(?:com|org|net|dev|io)\b", line, re.I):
            raise ValueError(f"{name}/README.md:{number}: move links to docs/install.md")
        if re.search(
            r"```|~~~|^\s*(?:/|\$ )|\binstall\b|/plugin\b|"
            r"\b(?:codex|claude|grok) plugin (?:marketplace|add|remove|update|list)\b",
            line, re.I,
        ):
            raise ValueError(f"{name}/README.md:{number}: move commands to docs/install.md")
    if len(re.findall(r"\b\w+\b", text)) < 40:
        raise ValueError(f"{name}/README.md: include at least 40 words of listing text")


def openai_ui(content, icon):
    """Add the shared icon to the OpenAI copy of the skill UI metadata."""
    header, newline, body = content.partition(b"\n")
    if header.strip() != b"interface:" or not newline:
        raise ValueError("Expected agents/openai.yaml to start with interface:")
    value = json.dumps(icon)
    fields = f"  icon_small: {value}\n  icon_large: {value}\n"
    return header + newline + fields.encode("utf-8") + body


def write_archive(destination, files):
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        for name, content in sorted(files.items()):
            # Stable timestamps and permissions make rebuilds reproducible.
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, content)
    print(destination)


def build(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in SKILLS:
        files = skill_files(name)
        claude = json.loads(files[CLAUDE_MANIFEST])
        check_claude_assets(name, files, claude)
        check_listing_readme(name, files["README.md"].decode("utf-8"))
        codex = json.loads(
            (ROOT / "plugins" / name / ".codex-plugin/plugin.json").read_text()
        )
        grok = json.loads(files[".grok-plugin/plugin.json"])
        cursor = json.loads(files[".cursor-plugin/plugin.json"])
        manifests = (claude, codex, grok, cursor)
        if any(manifest["name"] != name for manifest in manifests):
            raise ValueError(f"Plugin identity does not match folder: {name}")
        if len({manifest["version"] for manifest in manifests}) != 1:
            raise ValueError(f"Plugin versions differ: {name}")

        # Grok reads Git directly. Each ZIP should expose only its own manifest.
        shared = {
            path: content for path, content in files.items()
            if not path.startswith((".claude-plugin/", ".grok-plugin/", ".cursor-plugin/"))
        }
        license_text = (ROOT / "LICENSE").read_bytes()
        claude_files = {
            **shared,
            "LICENSE": license_text,
            CLAUDE_MANIFEST: files[CLAUDE_MANIFEST],
        }
        codex_files = {
            f"skills/{name}/{path}": content
            for path, content in shared.items()
        }
        ui_path = f"skills/{name}/agents/openai.yaml"
        codex_files[ui_path] = openai_ui(codex_files[ui_path], claude["icon"])
        codex_files[".codex-plugin/plugin.json"] = json_bytes(codex)
        codex_files["LICENSE"] = license_text
        codex_files["PRIVACY.md"] = (ROOT / "PRIVACY.md").read_bytes()

        for key in ("logo", "composerIcon"):
            icon = codex["interface"][key]
            if not icon.startswith("./") or icon[2:] not in codex_files:
                raise ValueError(f"Missing OpenAI icon for {name}: {icon}")

        for platform, bundle in (("claude", claude_files), ("openai", codex_files)):
            destination = output_dir / f"{name}-{platform}-{claude['version']}.zip"
            write_archive(destination, bundle)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir", type=Path, default=ROOT / "dist",
        help="Output directory (default: repository dist/); replaces matching ZIPs.",
    )
    build(parser.parse_args().output_dir.resolve())
