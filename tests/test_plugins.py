"""Offline release checks for the repository catalogs and generated ZIPs."""

import json
import stat
import struct
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts.package_plugins import ROOT, SKILLS, build, check_claude_assets, check_listing_readme


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PluginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        output = tempfile.TemporaryDirectory()
        cls.addClassCleanup(output.cleanup)
        cls.dist = Path(output.name)
        build(cls.dist)

    def test_catalogs_resolve_the_canonical_skills(self):
        for catalog in (".claude-plugin", ".cursor-plugin", ".grok-plugin", ".agents/plugins"):
            entries = read_json(f"{catalog}/marketplace.json")["plugins"]
            self.assertCountEqual([entry["name"] for entry in entries], SKILLS)
            for entry in entries:
                name, source = entry["name"], entry["source"]
                with self.subTest(catalog=catalog, name=name):
                    if catalog == ".agents/plugins":
                        self.assertEqual(source["source"], "local")
                        path = ROOT / source["path"] / "skills" / name
                    else:
                        path = ROOT / source
                    self.assertEqual(path.resolve(strict=True), ROOT / name)
                    self.assertIn(f"\nname: {name}\n", (path / "SKILL.md").read_text())
                    if catalog == ".cursor-plugin":
                        self.assertNotIn("skills", entry)
                        self.assertEqual(entry["logo"], "assets/icon.png")
                        self.assertTrue((path / entry["logo"]).is_file())

    def test_grok_discovery(self):
        index = read_json(".grok-plugin/plugin-index.json")["plugins"]
        self.assertCountEqual(index, SKILLS)
        for name in SKILLS:
            with self.subTest(name=name):
                grok = read_json(f"{name}/.grok-plugin/plugin.json")
                editor = read_json(f"{name}/.cursor-plugin/plugin.json")
                self.assertEqual(grok["skills"], ["./"])
                self.assertEqual(index[name]["version"], grok["version"])
                skills = index[name]["components"]["skills"]
                self.assertEqual([skill["name"] for skill in skills], [name])
                # The editor discovers a root SKILL.md only without these overrides.
                self.assertNotIn("skills", editor)
                self.assertFalse((ROOT / name / "skills").exists())
                self.assertNotIn("logo", editor)

    def test_claude_rejects_other_media_and_duplicate_references(self):
        # The hosted directory scans the Git folder, including files omitted from ZIPs.
        manifest = {"icon": "./assets/icon.png"}
        files = {"assets/icon.png": b"image", ".claude-plugin/plugin.json": json.dumps(manifest).encode()}
        check_claude_assets("example", files, manifest)
        for path, content in [
            ("agents/openai.yaml", b"  icon_small: ./assets/icon.png"),
            (".cursor-plugin/plugin.json", b'{"logo": "assets/icon.png"}'),
            ("SKILL.md", b"See icon.png"),
            ("README.md", b"![Example](images/preview.JPG)"),
            ("assets/other.png", b"extra image"),
            ("assets/type.woff2", b"extra font"),
        ]:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "image or font|Image or font"):
                check_claude_assets("example", {**files, path: content}, manifest)
        with self.assertRaisesRegex(ValueError, "Image or font reference"):
            check_claude_assets("example", files, {**manifest, "description": "See icon.png"})

    def test_listing_readmes_keep_commands_and_links_in_the_guide(self):
        guide = (ROOT / "docs/install.md").read_text()
        for name in SKILLS:
            listing = (ROOT / name / "README.md").read_text()
            check_listing_readme(name, listing)
            check_listing_readme(name, listing + "The Claude plugin can update a `README`.")
            self.assertIn(f"/plugin install {name}@", guide)
            self.assertIn(f"/{name}:{name} ", guide)
            for example in (
                f"/plugin install {name}@adamdroberts-skills",
                "/plugin marketplace add adamdroberts/agent-skills",
                "codex plugin marketplace add adamdroberts/agent-skills",
                "## Install and use",
                "Read the [guide](https://example.org/guide).",
                "See https://example.org or www.example.org.",
                "See github.com/adamdroberts/agent-skills.",
                "```bash",
            ):
                with self.subTest(name=name, example=example), self.assertRaisesRegex(
                    ValueError, "docs/install.md"
                ):
                    check_listing_readme(name, listing + example)
        with self.assertRaisesRegex(ValueError, "40 words"):
            check_listing_readme("example", "# Short listing")

    def test_archives_are_self_contained(self):
        for name in SKILLS:
            claude = read_json(f"{name}/.claude-plugin/plugin.json")
            version = claude["version"]
            for platform, manifest, prefix in [
                ("claude", ".claude-plugin/plugin.json", ""),
                ("openai", ".codex-plugin/plugin.json", f"skills/{name}/"),
            ]:
                archive = self.dist / f"{name}-{platform}-{version}.zip"
                with self.subTest(archive=archive.name), ZipFile(archive) as bundle:
                    self.assertIsNone(bundle.testzip())
                    for info in bundle.infolist():
                        self.assertTrue(stat.S_ISREG(info.external_attr >> 16))
                    manifests = [p for p in bundle.namelist() if p.endswith("/plugin.json")]
                    self.assertEqual(manifests, [manifest])
                    self.assertEqual(bundle.read("LICENSE"), (ROOT / "LICENSE").read_bytes())
                    for file in ("SKILL.md", "README.md", "assets/icon.png"):
                        self.assertEqual(bundle.read(prefix + file), (ROOT / name / file).read_bytes())
                    ui = bundle.read(prefix + "agents/openai.yaml").decode()
                    base_ui = (ROOT / name / "agents/openai.yaml").read_text()
                    if platform == "openai":
                        for key in ("icon_small", "icon_large"):
                            line = f'  {key}: "./assets/icon.png"\n'
                            self.assertEqual(ui.count(line), 1)
                            ui = ui.replace(line, "")
                    self.assertEqual(ui, base_ui)
                    if platform == "claude":
                        self.assertEqual(json.loads(bundle.read(manifest)), claude)
                        self.assertEqual(claude["skills"], ["./"])
                        self.assertEqual(claude["icon"], "./assets/icon.png")
                        for path in bundle.namelist():
                            if path != "assets/icon.png":
                                expected = 1 if path == manifest else 0
                                self.assertEqual(bundle.read(path).count(b"icon.png"), expected, path)
                    else:
                        self.assertEqual(bundle.read("PRIVACY.md"), (ROOT / "PRIVACY.md").read_bytes())
                        self.assertEqual(json.loads(bundle.read(manifest)),
                                         read_json(f"plugins/{name}/{manifest}"))

    def test_openai_listing(self):
        for name in SKILLS:
            with self.subTest(name=name):
                plugin = read_json(f"plugins/{name}/.codex-plugin/plugin.json")
                self.assertEqual(plugin["skills"], "./skills/")
                ui = plugin["interface"]
                for key in ("displayName", "shortDescription"):
                    self.assertTrue(0 < len(ui[key].strip()) <= 30)
                for prompt in ui["defaultPrompt"]:
                    self.assertTrue(0 < len(prompt) <= 128)
                self.assertEqual(ui["privacyPolicyURL"], plugin["repository"] + "/blob/main/PRIVACY.md")
                for key in ("logo", "composerIcon"):
                    self.assertEqual(ui[key], f"./skills/{name}/assets/icon.png")
                png = (ROOT / name / "assets/icon.png").read_bytes()
                self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
                width, height = struct.unpack(">II", png[16:24])
                self.assertEqual(width, height)
                self.assertTrue(48 <= width <= 4096)
                self.assertLessEqual(len(png), 5 * 1024 * 1024)
