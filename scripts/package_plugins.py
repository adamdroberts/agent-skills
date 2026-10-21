#!/usr/bin/env python3
"""Build self-contained Claude and OpenAI upload ZIPs from canonical skills."""

import argparse
import json
import stat
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("deep-documentation", "truthful-coder")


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
        claude = json.loads(files[".claude-plugin/plugin.json"])
        codex = json.loads(
            (ROOT / "plugins" / name / ".codex-plugin/plugin.json").read_text()
        )
        if claude["name"] != name or codex["name"] != name:
            raise ValueError(f"Plugin identity does not match folder: {name}")
        if claude["version"] != codex["version"]:
            raise ValueError(f"Claude and Codex versions differ: {name}")

        # Copy canonical bytes rather than archiving plugins/<name>/skills links.
        claude_files = {**files, "LICENSE": (ROOT / "LICENSE").read_bytes()}
        codex_files = {
            f"skills/{name}/{path}": content
            for path, content in files.items()
            if not path.startswith(".claude-plugin/")
        }
        codex_files[".codex-plugin/plugin.json"] = json_bytes(codex)
        codex_files["LICENSE"] = (ROOT / "LICENSE").read_bytes()

        for manifest, bundle, icons in (
            (claude, claude_files, [claude["icon"]]),
            (codex, codex_files, [codex["interface"][key] for key in ("logo", "composerIcon")]),
        ):
            for icon in icons:
                if not icon.startswith("./") or icon[2:] not in bundle:
                    raise ValueError(f"Missing packaged icon for {manifest['name']}: {icon}")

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
