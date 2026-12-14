#!/usr/bin/env python3
"""Generate the Oh My Pi plugin resources from the canonical agent definitions."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / ".agents"
TOOL_MAP = {
    "read": ("read",),
    "search": ("grep", "glob", "find"),
    "edit": ("edit", "write"),
    "execute": ("bash",),
    "web": ("web_search",),
    "todo": ("todo",),
    "agent": ("task", "wait"),
}


def resources():
    result = {}
    for path in sorted(SOURCE.glob("*.agent.md")):
        text = path.read_text(encoding="utf-8")
        _, frontmatter, body = text.split("---\n", 2)
        fields = dict(line.split(": ", 1) for line in frontmatter.strip().splitlines())
        name = path.name.removesuffix(".agent.md")
        description = json.loads(fields["description"])
        source_tools = [tool.strip() for tool in fields["tools"].strip("[]").split(",")]
        tools = [mapped for tool in source_tools for mapped in TOOL_MAP[tool]]
        header = [
            "---",
            f"name: {name}",
            f"description: {json.dumps(description, ensure_ascii=False)}",
            f"tools: {', '.join(tools)}",
        ]
        if "agent" in source_tools:
            header.append('spawns: "*"')
        result[ROOT / "agents" / f"{name}.md"] = (
            "\n".join([*header, "---", ""]) + body
        ).encode("utf-8")
    for path in sorted((SOURCE / "skills").rglob("*")):
        if path.is_file():
            result[ROOT / "skills" / path.relative_to(SOURCE / "skills")] = path.read_bytes()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check for missing or stale resources")
    args = parser.parse_args()
    expected = resources()
    existing = {
        path
        for directory in (ROOT / "agents", ROOT / "skills")
        if directory.exists()
        for path in directory.rglob("*")
        if path.is_file()
    }
    stale = sorted(existing - expected.keys())
    changed = [path for path, data in expected.items() if not path.is_file() or path.read_bytes() != data]
    if args.check:
        for path in sorted([*stale, *changed]):
            print(f"Out of sync: {path.relative_to(ROOT)}", file=sys.stderr)
        return int(bool(stale or changed))
    if stale:
        for path in stale:
            print(f"Remove obsolete generated resource: {path.relative_to(ROOT)}", file=sys.stderr)
        return 1
    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(expected[path])
    return 0


if __name__ == "__main__":
    sys.exit(main())
