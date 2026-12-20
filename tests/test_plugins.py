"""Offline release checks for the repository catalogs and generated ZIPs."""

import json
import stat
import struct
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts.package_plugins import ROOT, SKILLS, build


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
                self.assertEqual(editor["logo"], "assets/icon.png")
                self.assertTrue((ROOT / name / editor["logo"]).is_file())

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
                    for file in ("SKILL.md", "README.md", "assets/icon.png", "agents/openai.yaml"):
                        self.assertEqual(bundle.read(prefix + file), (ROOT / name / file).read_bytes())
                    if platform == "claude":
                        self.assertEqual(json.loads(bundle.read(manifest)), claude)
                        self.assertEqual(claude["skills"], ["./"])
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
