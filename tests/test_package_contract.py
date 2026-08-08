#!/usr/bin/env python3
"""Regression tests for package structure and validator behavior."""

from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageContractTests(unittest.TestCase):
    def read(self, relative: str) -> str:
        return (ROOT / relative).read_text(encoding="utf-8")

    def run_validator(self, root: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["python3", "tests/validate_package.py"],
            cwd=root,
            text=True,
            capture_output=True,
            check=False,
        )

    def copy_package(self) -> tempfile.TemporaryDirectory[str]:
        temporary = tempfile.TemporaryDirectory(prefix="ccar-package-test-")
        destination = Path(temporary.name) / "repo"
        shutil.copytree(ROOT, destination, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        return temporary

    def test_blueprint_metadata_mismatch_fails_validation(self) -> None:
        temporary = self.copy_package()
        self.addCleanup(temporary.cleanup)
        clone = Path(temporary.name) / "repo"
        template = clone / "templates/learner-state.md"
        template.write_text(template.read_text().replace("Blueprint: CCAR-P v1.0", "Blueprint: CCAR-P v9.9", 1))
        result = self.run_validator(clone)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("blueprint metadata", result.stdout.lower())

    def test_broken_root_markdown_link_fails_validation(self) -> None:
        temporary = self.copy_package()
        self.addCleanup(temporary.cleanup)
        clone = Path(temporary.name) / "repo"
        readme = clone / "README.md"
        readme.write_text(readme.read_text().replace("(NOTICE.md)", "(MISSING.md)", 1))
        result = self.run_validator(clone)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("broken internal", result.stdout.lower())

    def test_broken_shipped_template_link_fails_validation(self) -> None:
        temporary = self.copy_package()
        self.addCleanup(temporary.cleanup)
        clone = Path(temporary.name) / "repo"
        template = clone / "templates/learner-state.md"
        template.write_text(template.read_text() + "\n[broken](../references/DOES-NOT-EXIST.md)\n")
        result = self.run_validator(clone)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("templates/learner-state.md", result.stdout)
        self.assertIn("broken internal", result.stdout.lower())

    def test_copy_edit_of_non_legal_prose_does_not_break_validation(self) -> None:
        temporary = self.copy_package()
        self.addCleanup(temporary.cleanup)
        clone = Path(temporary.name) / "repo"
        rubric = clone / "references/question-rubric.md"
        rubric.write_text(
            rubric.read_text().replace(
                "reasoning lenses—not universal answer-shape shortcuts",
                "reasoning aids rather than universal shortcuts",
                1,
            )
        )
        result = self.run_validator(clone)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_internal_product_brief_is_not_runtime_required(self) -> None:
        temporary = self.copy_package()
        self.addCleanup(temporary.cleanup)
        clone = Path(temporary.name) / "repo"
        for relative in ("PRODUCT-BRIEF.md", "docs/PRODUCT-BRIEF.md"):
            path = clone / relative
            if path.exists():
                path.unlink()
        result = self.run_validator(clone)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_handoff_excludes_private_identity_and_outcome(self) -> None:
        handoff = self.read("templates/ai-handoff.md").lower()
        self.assertIn("prior-cycle outcome", handoff)
        self.assertIn("score", handoff)
        self.assertIn("employer", handoff)
        self.assertIn("identifying information", handoff)

    def test_objective_map_uses_certification_page_not_vendor_cdn(self) -> None:
        objectives = self.read("references/ccar-p-objectives.md")
        self.assertNotIn("s3-accelerate.amazonaws.com", objectives)
        self.assertNotIn("SHA-256", objectives)
        self.assertIn("Official certification page:", objectives)

    def test_objective_map_does_not_embed_volatile_exam_mechanics(self) -> None:
        objectives = self.read("references/ccar-p-objectives.md")
        self.assertNotIn("## Exam mechanics", objectives)
        self.assertNotIn("720", objectives)

    def test_consolidation_is_merged_into_source_policy(self) -> None:
        self.assertFalse((ROOT / "references/consolidation.md").exists())
        policy = self.read("references/source-and-integrity-policy.md")
        self.assertIn("## Cross-AI consolidation", policy)

    def test_skill_does_not_embed_scaled_score_fact(self) -> None:
        skill = self.read("SKILL.md")
        self.assertNotIn("720", skill)
        self.assertIn("source-and-integrity-policy.md", skill)

    def test_objective_selection_lives_only_in_workflow(self) -> None:
        objectives = self.read("references/ccar-p-objectives.md")
        self.assertNotIn("## Selection guidance", objectives)

    def test_readme_runtime_coverage_matches_matrix(self) -> None:
        behavior = self.read("tests/behavior-cases.md")
        statuses: list[str] = []
        for line in behavior.splitlines():
            if re.match(r"^\| B\d+ \|", line):
                cells = [cell.strip().lower() for cell in line.strip("|").split("|")]
                statuses.extend(cells[1:4])

        passed = sum(status == "pass" for status in statuses)
        blocked = sum(status.startswith("blocked") for status in statuses)
        not_run = len(statuses) - passed - blocked

        readme = self.read("README.md")
        row = re.search(r"(?m)^\| Cross-agent matrix \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", readme)
        self.assertIsNotNone(row, "README requires a structured runtime-coverage row")
        assert row is not None
        reported = tuple(map(int, row.groups()))
        self.assertEqual(reported, (passed, blocked, not_run, len(statuses)))
        self.assertNotIn("working MVP", readme)

    def test_skill_defines_stop_summary(self) -> None:
        skill = self.read("SKILL.md")
        self.assertRegex(skill, r"(?i)on stop[^.]*next objective[^.]*compact status summary")

    def test_practice_format_mix_is_balanced_and_not_an_exam_claim(self) -> None:
        skill = self.read("SKILL.md").lower()
        rubric = self.read("references/question-rubric.md").lower()
        state = self.read("templates/learner-state.md").lower()
        self.assertRegex(skill, r"(?i)(?:single-choice.*multiple-response|multiple-response.*single-choice)")
        self.assertRegex(skill, r"(?i)(?:10|ten)[- ](?:item|question).*block")
        self.assertIn("not a claim about live exam composition", skill)
        self.assertIn("## format mix", rubric)
        self.assertIn("current 10-item format block", state)

    def test_format_mix_has_deterministic_start_and_learner_override(self) -> None:
        skill = self.read("SKILL.md").lower()
        rubric = self.read("references/question-rubric.md").lower()
        self.assertRegex(skill, r"(?is)(?:begin|start).*block.*single-choice.*(?:no|without).*previous format")
        self.assertRegex(rubric, r"(?is)(?:begin|start).*block.*single-choice.*(?:no|without).*previous format")
        self.assertRegex(skill, r"(?is)learner.*practice-format preference.*otherwise.*default")

    def test_format_mix_copy_edit_does_not_break_contract(self) -> None:
        temporary = self.copy_package()
        self.addCleanup(temporary.cleanup)
        clone = Path(temporary.name) / "repo"
        skill = clone / "SKILL.md"
        skill.write_text(
            skill.read_text().replace(
                "For each completed 10-item practice block, generate five single-choice and five multiple-response items.",
                "Balance each ten-question practice block equally across single-choice and multiple-response formats.",
                1,
            )
        )
        result = subprocess.run(
            [
                "python3",
                "-m",
                "unittest",
                "-q",
                "tests.test_package_contract.PackageContractTests.test_practice_format_mix_is_balanced_and_not_an_exam_claim",
            ],
            cwd=clone,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_correct_incorrect_matrix_is_a_multiple_response_subtype(self) -> None:
        skill = self.read("SKILL.md").lower()
        rubric = self.read("references/question-rubric.md").lower()
        behavior = self.read("tests/behavior-cases.md").lower()
        self.assertRegex(skill, r"(?is)three[- ]statement.*correct.*incorrect.*multiple-response")
        self.assertRegex(rubric, r"(?is)all three.*(?:classified|answered).*before.*grad")
        self.assertRegex(rubric, r"(?is)evaluat.*each statement.*independent")
        self.assertIn("correct/incorrect matrix", behavior)

    def test_readme_documents_common_usage_prompts(self) -> None:
        readme = self.read("README.md").lower()
        self.assertIn("## how to use", readme)
        self.assertRegex(readme, r"(?is)quiz.*one.*(?:question|item).*time")
        self.assertRegex(readme, r"(?is)learn.*topic.*compact explanation")
        self.assertRegex(readme, r"(?is)give me a rag question[^`]*mark each[^`]*correct[^`]*incorrect")
        self.assertRegex(readme, r"(?is)readiness.*consolidat.*handoff")


if __name__ == "__main__":
    unittest.main()
