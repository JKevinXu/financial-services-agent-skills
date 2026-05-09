#!/usr/bin/env python3
"""Print combined prompt context for one portable financial-services skill."""
from pathlib import Path
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("skill", help="Skill slug, e.g. market-researcher")
parser.add_argument("--max-source-skills", type=int, default=3)
args = parser.parse_args()

root = Path(__file__).resolve().parents[1]
skill_dir = root / "skills" / args.skill
if not skill_dir.exists():
    raise SystemExit(f"Unknown skill: {args.skill}")

parts = [
    "# Runtime Skill Instructions\n\n" + (skill_dir / "SKILL.md").read_text(),
    "# Source Agent Prompt\n\n" + (skill_dir / "references" / "agent-prompt.md").read_text(),
]

for path in sorted((skill_dir / "references").glob("source-skill-*.md"))[: args.max_source_skills]:
    parts.append(f"# Source Skill: {path.name}\n\n" + path.read_text())

print("\n\n---\n\n".join(parts))
