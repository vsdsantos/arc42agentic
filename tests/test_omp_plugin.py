"""Checks for the generated Oh My Pi plugin distribution."""

import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent


class OmpPluginTests(unittest.TestCase):
    def test_generated_resources_are_current(self):
        result = subprocess.run(
            [sys.executable, ROOT / "tools" / "sync_omp_plugin.py", "--check"],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_manifest_includes_discoverable_resources(self):
        manifest = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertIn("omp", manifest)
        self.assertTrue({"agents/", "skills/"} <= set(manifest["files"]))
        for source in (ROOT / ".agents").glob("*.agent.md"):
            name = source.name.removesuffix(".agent.md")
            agent = (ROOT / "agents" / f"{name}.md").read_text(encoding="utf-8")
            self.assertTrue(agent.startswith(f"---\nname: {name}\ndescription: "), name)
            source_header = source.read_text(encoding="utf-8").split("---\n", 2)[1]
            header = agent.split("---\n", 2)[1]
            tools = next(line for line in header.splitlines() if line.startswith("tools: "))
            if "agent" in source_header.split("tools: ", 1)[1].splitlines()[0]:
                self.assertIn("task", tools)
                self.assertIn('spawns: "*"', header)
            if "execute" in source_header.split("tools: ", 1)[1].splitlines()[0]:
                self.assertIn("bash", tools)
        self.assertEqual(
            len(list((ROOT / ".agents" / "skills").glob("*/SKILL.md"))),
            len(list((ROOT / "skills").glob("*/SKILL.md"))),
        )


if __name__ == "__main__":
    unittest.main()
