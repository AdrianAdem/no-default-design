#!/usr/bin/env python3
"""Check the file structure of this repository. Standard library only.

Usage:  python3 tools/check_repo.py
Exit code 0 when everything holds, 1 otherwise.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "no-default-design"
SKILL = PLUGIN / "skills" / "no-default-design"
CARD_DIRS = {"styles": ("**Fits:**", 60), "industries": ("**Use when:**", 80)}
problems = []


def check(condition, message):
    if not condition:
        problems.append(message)


def rel(path):
    return path.relative_to(ROOT).as_posix()


def headings(text):
    return [line for line in text.splitlines() if line.startswith("## ")]


def manifests():
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    plugin = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
    for entry in market["plugins"]:
        check((ROOT / entry["source"] / ".claude-plugin" / "plugin.json").is_file(),
              f"marketplace source {entry['source']} has no plugin manifest")
    changelog = (ROOT / "CHANGELOG.md").read_text()
    check(f"## {plugin['version']}" in changelog,
          f"CHANGELOG.md has no entry for version {plugin['version']}")
    for name in ("LICENSE", "NOTICE.md"):
        check((ROOT / name).read_bytes() == (PLUGIN / name).read_bytes(),
              f"{name} differs between the root and the plugin folder")


def skill_file():
    text = (SKILL / "SKILL.md").read_text()
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    check(front, "SKILL.md has no frontmatter")
    if front:
        fields = dict(line.split(": ", 1) for line in front.group(1).splitlines() if ": " in line)
        check(fields.get("name") == SKILL.name, "SKILL.md name must match its folder")
        check(0 < len(fields.get("description", "")) <= 1024,
              "SKILL.md description must be 1 to 1024 characters")
    check(len(text.splitlines()) <= 200, "SKILL.md is over 200 lines; move detail to rules/")


def cards():
    for folder, (marker, limit) in CARD_DIRS.items():
        template = (SKILL / folder / "_TEMPLATE.md").read_text()
        for path in sorted((SKILL / folder).glob("*.md")):
            if path.name.startswith("_"):
                continue
            text = path.read_text()
            check(text.startswith("# "), f"{rel(path)}: must start with a title")
            check(marker in text, f"{rel(path)}: missing {marker}")
            check(headings(text) == headings(template),
                  f"{rel(path)}: headings must match {folder}/_TEMPLATE.md")
            check(len(text.splitlines()) <= limit, f"{rel(path)}: over {limit} lines")


def references():
    """Every file the skill names must exist, and every relative link must resolve."""
    named = re.compile(r"`((?:rules|styles|industries|templates|scripts)/[\w.-]+\.(?:md|py))")
    for path in [*SKILL.rglob("*.md"), *(PLUGIN / "agents").glob("*.md")]:
        for target in named.findall(path.read_text()):
            check((SKILL / target).is_file(), f"{rel(path)}: names missing file {target}")
    link = re.compile(r"\]\((?!https?:|#|mailto:)([^)\s#]+)")
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or path.name == "output.md":
            continue
        for target in link.findall(path.read_text()):
            check((path.parent / target).exists(), f"{rel(path)}: broken link {target}")


def flattener():
    order = (SKILL / "scripts" / "build_system_prompt.py").read_text()
    for path in (SKILL / "rules").glob("*.md"):
        check(f'"{path.name}"' in order, f"build_system_prompt.py leaves out rules/{path.name}")


for step in (manifests, skill_file, cards, references, flattener):
    step()
for problem in problems:
    print("FAIL", problem)
print(f"structure check: {len(problems)} problem(s)")
sys.exit(1 if problems else 0)
