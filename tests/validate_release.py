"""Offline structural checks; does not evaluate model output quality."""
import json
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
def read(path):
    return (root / path).read_text(encoding="utf-8")
def load(path):
    return json.loads(read(path))
errors = []
catalogue = load("catalogue.json")
skills = {p.parent.name for p in (root / "skills").glob("*/SKILL.md")}
names = catalogue["skills"]
cases = load("tests/skill-cases.json")
if len(names) != 50 or set(names) != skills:
    errors.append("Catalogue must list exactly the 50 skills")
if len(cases) != 50 or {c["skill"] for c in cases} != skills:
    errors.append("Benchmark cases must cover every skill exactly once")
for case in cases:
    if not case.get("input") or not case.get("expected_artifacts") or not case.get("checks"):
        errors.append("Incomplete benchmark: " + case["skill"])
for path in ("plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "catalogue.json"):
    obj = load(path)
    version = obj.get("version", obj.get("metadata", {}).get("version"))
    if version != "1.0.0":
        errors.append(path + ": inconsistent version")
for name in sorted(skills):
    content = read("skills/" + name + "/SKILL.md")
    if not re.search(r"(?m)^name: " + re.escape(name) + r"$", content):
        errors.append(name + ": frontmatter name mismatch")
    for alternatives in (("## Workflow", "## Specialized workflow"), ("## Output contract",),
                         ("## Athenous MCP usage", "## Athenous MCP and data access")):
        if not any(h in content for h in alternatives):
            errors.append(name + ": missing " + alternatives[0])
    if re.search(r"(?m)^- .*\.:", content):
        errors.append(name + ": malformed bullet punctuation")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Validated 50 skills, 50 benchmark cases and release metadata.")
