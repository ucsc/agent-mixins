#!/usr/bin/env python3
"""Check that every mixin has the agreed shape. Exits 1 and lists the problems if any does not.

Usage: python3 scripts/check.py [REPO_FOLDER]    (default: this repository; reads files only)
"""
import argparse
import re
import sys
from pathlib import Path

SECTIONS = ["Why", "When it applies", "Expected behavior", "When not to use it"]
MAX_CHARS = 3500


def check_mixin(path, skill_text):
    text = path.read_text(encoding="utf-8")
    problems = []
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fields = dict(re.findall(r"^(\w+): *(.+)$", front.group(1), re.M)) if front else {}
    if fields.get("name") != path.stem:
        problems.append("frontmatter name must match the file name")
    if not fields.get("version", "").isdigit():
        problems.append("frontmatter needs a whole-number version")
    if not fields.get("description"):
        problems.append("frontmatter needs a description")
    if re.findall(r"^## (.+)$", text, re.M) != SECTIONS:
        problems.append("sections must be: " + ", ".join(SECTIONS))
    rules = re.findall(r"^- \*\*([A-Z]+)-(\d+):\*\*", text, re.M)
    if not rules or len({prefix for prefix, _ in rules}) != 1:
        problems.append("expected behavior needs numbered rules with one prefix")
    if len(rules) != len(set(rules)):
        problems.append("a rule number is used twice")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters; the limit is {MAX_CHARS}")
    if f"references/{path.name}" not in skill_text:
        problems.append("not linked from SKILL.md")
    return [f"{path.name}: {p}" for p in problems]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    skill = parser.parse_args().repo / "skills" / "mixins"
    mixins = sorted((skill / "references").glob("*.md"))
    if not mixins:
        sys.exit(f"no mixins found in {skill / 'references'}")
    skill_text = (skill / "SKILL.md").read_text(encoding="utf-8")
    problems = [p for m in mixins for p in check_mixin(m, skill_text)]
    print("\n".join(problems) or f"OK: {len(mixins)} mixins")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
