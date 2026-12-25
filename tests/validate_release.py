"""Offline structural checks; does not evaluate model output quality."""
import json
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
from hosted_mcp_docs import hosted_tool_names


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

try:
    documented_tools = hosted_tool_names()
except ValueError as exc:
    errors.append(str(exc))
    documented_tools = []
if len(documented_tools) != 52 or len(set(documented_tools)) != 52:
    errors.append("public MCP docs: expected 52 unique documented hosted tools")

catalogue_doc = read("docs/catalogue.md")
if not re.search(r"(?m)^Version 1\.0\.0\.", catalogue_doc):
    errors.append("docs/catalogue.md: version must match 1.0.0 release metadata")

for name in sorted(skills):
    content = read("skills/" + name + "/SKILL.md")
    if not re.search(r"(?m)^name: " + re.escape(name) + r"$", content):
        errors.append(name + ": frontmatter name mismatch")
    for alternatives in (("## Workflow", "## Specialized workflow"), ("## Output contract",),
                         ("## Athenous MCP usage", "## Athenous MCP and data access")):
        if not any(h in content for h in alternatives):
            errors.append(name + ": missing " + alternatives[0])

    # Guard against known false or stale capability/plan claims. These checks
    # are deliberately narrow to avoid flagging legitimate manual workflows.
    forbidden = (
        r"\bAgency plan\b",
        r"\bStarter or higher\b",
        r"\bStarter plan\b",
        r"free account includes two social channels",
        r"Build and launch this campaign in Athenous",
        r"Turn this plan into scheduled posts in Athenous",
        r"Schedule these posts in Athenous",
        r"Claude can read your synced results",
        r"See the Agency plan",
    )
    for pattern in forbidden:
        if re.search(pattern, content, re.IGNORECASE):
            errors.append(name + ": unsupported Athenous claim matches " + pattern)

    if "## Athenous tools" not in content:
        errors.append(name + ": missing Athenous tools section")
    if "## Next step in Athenous" in content:
        next_step = content.split("## Next step in Athenous", 1)[1]
        if "developers.athenous.io/mcp" not in next_step:
            errors.append(name + ": Athenous next step must link to the canonical MCP docs")
        if not re.search(r"hosted OAuth", next_step, re.IGNORECASE):
            errors.append(name + ": Athenous next step must state hosted OAuth boundaries")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Validated {len(skills)} Skills, {len(cases)} benchmark cases, capability claims and release metadata.")
