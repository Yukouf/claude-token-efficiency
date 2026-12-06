#!/usr/bin/env python3
"""Static checks: skill frontmatter, JSON files, local Markdown links, image sizes, version sync."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "plugins/token-efficiency/skills/token-efficiency/SKILL.md"
PLUGIN = ROOT / "plugins/token-efficiency/.claude-plugin/plugin.json"
MAX_IMAGE_KB = 400
errors = []


def check_skill():
    text = SKILL.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{SKILL}: missing YAML frontmatter")
        return
    fm = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    name = fm.get("name", "").strip()
    desc = fm.get("description", "").strip()
    if name != SKILL.parent.name:
        errors.append(f"SKILL.md name '{name}' does not match folder '{SKILL.parent.name}'")
    if not desc or len(desc) > 1024:
        errors.append(f"SKILL.md description missing or longer than 1024 chars ({len(desc)})")
    words = len(text.split())
    if words > 400:
        errors.append(f"SKILL.md has {words} words; keep it under 400")


def check_json():
    for p in ROOT.rglob("*.json"):
        if ".git" in p.parts or "results" in p.parts:
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{p.relative_to(ROOT)}: invalid JSON ({e})")


def check_links():
    pattern = re.compile(r"""(?:\]\(|src=")([^)"#\s]+)""")
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or "results" in md.parts:
            continue
        for target in pattern.findall(md.read_text(encoding="utf-8")):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (md.parent / target).exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link {target}")


def check_images():
    for p in (ROOT / "assets").iterdir():
        if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif"}:
            kb = p.stat().st_size // 1024
            if kb > MAX_IMAGE_KB:
                errors.append(f"{p.relative_to(ROOT)}: {kb} KB exceeds {MAX_IMAGE_KB} KB")


def check_version():
    version = json.loads(PLUGIN.read_text(encoding="utf-8"))["version"]
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    first = re.search(r"^## v(\S+)", changelog, re.M)
    if not first or first.group(1) != version:
        errors.append(f"plugin.json version {version} does not match latest CHANGELOG entry")
    short = ".".join(version.split(".")[:2])
    for readme in ("README.md", "README_en.md"):
        if f"version-{short}-" not in (ROOT / readme).read_text(encoding="utf-8"):
            errors.append(f"{readme}: version badge is not {short}")


for check in (check_skill, check_json, check_links, check_images, check_version):
    check()

if errors:
    print("\n".join(f"error: {e}" for e in errors))
    sys.exit(1)
print("All static checks passed.")
