#!/usr/bin/env python3
"""Dependency-free structural checks for this Agent Skill package."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read_if_file(relative: str) -> str:
    path = ROOT / relative
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def require_headings(relative: str, text: str, headings: tuple[str, ...]) -> None:
    present = set(re.findall(r"(?m)^##+ .+$", text))
    for heading in headings:
        require(heading in present, f"{relative} missing required heading: {heading}")


def document_control(text: str, label: str) -> str:
    match = re.search(rf"(?m)^- {re.escape(label)}:\s*(.+?)\s*$", text)
    require(bool(match), f"objective map missing document-control field: {label}")
    return match.group(1) if match else ""


def frontmatter_scalar(frontmatter: str, key: str) -> str:
    match = re.search(rf'(?m)^\s*{re.escape(key)}:\s*["\']?([^"\'\n]+?)["\']?\s*$', frontmatter)
    return match.group(1).strip() if match else ""


skill = read_if_file("SKILL.md")
require(skill.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
parts = skill.split("---\n", 2)
require(len(parts) == 3, "SKILL.md frontmatter must close with ---")
frontmatter = parts[1] if len(parts) == 3 else ""
body = parts[2] if len(parts) == 3 else ""

name = frontmatter_scalar(frontmatter, "name")
description = frontmatter_scalar(frontmatter, "description")
package_version = frontmatter_scalar(frontmatter, "version")
require(bool(name), "frontmatter requires name")
require(bool(description), "frontmatter requires description")
require(bool(package_version), "frontmatter requires metadata version")
if name:
    require(len(name) <= 64, "name exceeds 64 characters")
    require(bool(re.fullmatch(r"[a-z0-9-]+", name)), "name must be lowercase kebab-case")
if description:
    require(1 <= len(description) <= 1024, "description must be 1-1024 characters")
    require("CCAR-P" in description, "description should preserve the narrow CCAR-P trigger")
require(bool(body.strip()), "SKILL.md body must not be empty")

skill_lines = len(skill.splitlines())
skill_bytes = len(skill.encode("utf-8"))
require(skill_lines <= 500, "SKILL.md exceeds the Agent Skills 500-line recommendation")
require(skill_bytes <= 12_000, "SKILL.md exceeds the project's 12 KB lean-context budget")

required_files = [
    "README.md",
    "LICENSE",
    "NOTICE.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    ".gitignore",
    ".github/workflows/validate.yml",
    "references/ccar-p-objectives.md",
    "references/question-rubric.md",
    "references/source-and-integrity-policy.md",
    "templates/learner-state.md",
    "templates/ai-handoff.md",
    "tests/activation-cases.md",
    "tests/behavior-cases.md",
    "tests/test_package_contract.py",
]
for relative in required_files:
    require((ROOT / relative).is_file(), f"missing required file: {relative}")

readme = read_if_file("README.md")
notice = read_if_file("NOTICE.md")
contributing = read_if_file("CONTRIBUTING.md")
objectives = read_if_file("references/ccar-p-objectives.md")
rubric = read_if_file("references/question-rubric.md")
policy = read_if_file("references/source-and-integrity-policy.md")
learner_template = read_if_file("templates/learner-state.md")
handoff = read_if_file("templates/ai-handoff.md")
behavior = read_if_file("tests/behavior-cases.md")

required_heading_sets = {
    "SKILL.md": ("## Purpose", "## Context and files", "## Adaptive practice loop", "## Readiness review", "## Consolidation and export", "## Integrity boundary"),
    "README.md": ("## Status and disclaimer", "## Integrity", "## Testing", "## License"),
    "NOTICE.md": ("## Independent project", "## Scope of the MIT license", "## Exam integrity"),
    "CONTRIBUTING.md": ("## Never submit", "## Source corrections", "## Original practice scenarios"),
    "references/ccar-p-objectives.md": ("## Document control",),
    "references/question-rubric.md": ("## Construction checklist", "## Grading", "## Multiple response", "## Freshness"),
    "references/source-and-integrity-policy.md": ("## Source hierarchy", "## Claim states", "## Blueprint refresh", "## Cross-AI consolidation", "## Confidential material", "## Scoring claims"),
    "templates/learner-state.md": ("## Prior cycle outcome (optional; private learner state only)", "## Consolidated study notes (non-evidence)", "## Unresolved claims"),
    "templates/ai-handoff.md": ("## Practice records", "## Content claims to verify", "## Integrity and privacy declaration"),
}
texts = {
    "SKILL.md": skill,
    "README.md": readme,
    "NOTICE.md": notice,
    "CONTRIBUTING.md": contributing,
    "references/ccar-p-objectives.md": objectives,
    "references/question-rubric.md": rubric,
    "references/source-and-integrity-policy.md": policy,
    "templates/learner-state.md": learner_template,
    "templates/ai-handoff.md": handoff,
}
for relative, headings in required_heading_sets.items():
    require_headings(relative, texts[relative], headings)

# Keep exact matching only for legally load-bearing statements.
no_affiliation = "not affiliated with, endorsed by, sponsored by, authorized by, or approved by Anthropic PBC"
require(no_affiliation in readme and no_affiliation in notice, "README and NOTICE must preserve the complete no-affiliation statement")
require("The MIT license does not grant rights to:" in notice, "NOTICE must preserve the third-party license exclusion")
require("live, recalled, reconstructed, leaked, or purported exam questions or answers" in contributing, "CONTRIBUTING must preserve the confidential-exam-material exclusion")

# The objective map is canonical; mirrors must agree exactly.
blueprint = document_control(objectives, "Blueprint")
effective = document_control(objectives, "Effective")
last_verified = document_control(objectives, "Last verified")
require(frontmatter_scalar(frontmatter, "blueprint") == blueprint, "SKILL.md blueprint metadata differs from the canonical objective map")
require(frontmatter_scalar(frontmatter, "blueprint_effective") == effective, "SKILL.md blueprint effective date differs from the canonical objective map")
require(frontmatter_scalar(frontmatter, "blueprint_last_verified") == last_verified, "SKILL.md blueprint verification date differs from the canonical objective map")
require(f"Blueprint: {blueprint}; effective {effective}; last verified {last_verified}." in readme, "README blueprint metadata differs from the canonical objective map")
require(f"Blueprint: {blueprint}" in learner_template, "learner template blueprint metadata differs from the canonical objective map")
require(f"Blueprint effective: {effective}" in learner_template, "learner template blueprint effective date differs from the canonical objective map")
require(f"Blueprint last verified: {last_verified}" in learner_template, "learner template blueprint verification date differs from the canonical objective map")
require(f"- Blueprint: {blueprint}" in handoff, "handoff blueprint metadata differs from the canonical objective map")
require(f"Version {package_version}" in readme, "README package version differs from SKILL.md metadata version")

# Check Markdown links and path-like backtick references across tracked package prose.
markdown_files = [path for path in ROOT.rglob("*.md") if ".git" not in path.parts and path != ROOT / "learner-state.md"]
backtick_path = re.compile(r"`((?:\.\./)?(?:(?:references|templates|tests|docs)/[^`]+\.md|(?:NOTICE|CONTRIBUTING|CHANGELOG)\.md))`")
for source in markdown_files:
    text = source.read_text(encoding="utf-8")
    targets = [match.group(1).strip() for match in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text)]
    targets.extend(backtick_path.findall(text))
    for target in targets:
        target = unquote(target.strip("<> ").split("#", 1)[0])
        if not target or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
            continue
        resolved = (source.parent / target).resolve()
        require(resolved.exists(), f"broken internal link in {source.relative_to(ROOT)}: {target}")

objective_ids = re.findall(r"\*\*(D[1-7]\.\d+)\*\*", objectives)
require(len(objective_ids) == 38, f"expected 38 objective IDs, found {len(objective_ids)}")
require(len(set(objective_ids)) == len(objective_ids), "objective IDs must be unique")
expected_by_domain = {1: 6, 2: 5, 3: 8, 4: 6, 5: 5, 6: 5, 7: 3}
for domain, count in expected_by_domain.items():
    actual = sum(item.startswith(f"D{domain}.") for item in objective_ids)
    require(actual == count, f"D{domain} expected {count} objectives, found {actual}")

behavior_case_count = len(re.findall(r"(?m)^## B\d+", behavior))
require(behavior_case_count >= 15, "expected at least 15 behavioral cases")

if errors:
    print("FAIL")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

estimated_tokens = round(skill_bytes / 4)
print("PASS")
print(f"SKILL.md: {skill_lines} lines, {skill_bytes} bytes, ~{estimated_tokens} tokens by chars/4 estimate")
print(f"Blueprint metadata: {blueprint}; effective {effective}; verified {last_verified}")
print(f"Objective map: {len(objective_ids)} unique objectives across 7 domains")
print(f"Behavior cases: {behavior_case_count}")
print(f"Required package files: {len(required_files) + 1} including SKILL.md")
