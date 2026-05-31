from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
PATTERN_ROOT = REPO_ROOT / "ecosystem" / "scena-pattern-library"

CATEGORIES = (
    "branching",
    "conversational",
    "error-handling",
    "multi-agent",
    "multi-persona",
    "planning",
    "provider-integrated",
    "replay-debug",
    "retrieval",
    "tool-use",
)

REQUIRED_CATEGORY_FILES = (
    "pattern.md",
    "README.md",
    "examples/usage-example.md",
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_pattern_structure_and_completeness() -> None:
    assert PATTERN_ROOT.exists()
    for category in CATEGORIES:
        category_dir = PATTERN_ROOT / category
        assert category_dir.exists(), f"Missing category directory: {category}"
        for rel in REQUIRED_CATEGORY_FILES:
            assert (category_dir / rel).exists(), f"Missing required file for {category}: {rel}"
        templates = sorted((category_dir / "templates").glob("*.scena.chord"))
        assert len(templates) >= 3, f"Expected at least 3 templates in {category}"


def test_pattern_determinism_and_cross_links() -> None:
    for category in CATEGORIES:
        pattern_text = _read(PATTERN_ROOT / category / "pattern.md")
        readme_text = _read(PATTERN_ROOT / category / "README.md")
        assert "deterministic" in pattern_text.lower()
        assert "governance" in pattern_text.lower()
        assert "Cross-links" in readme_text
        assert "../../blueprints/persona/README.md" in readme_text
        assert "../../blueprints/capability/README.md" in readme_text
        assert "../../blueprints/provider/README.md" in readme_text


def test_pattern_governance_alignment() -> None:
    maintenance_text = _read(PATTERN_ROOT / "maintenance.md")
    assert "no changes under chord/ or chorais/" in maintenance_text
    assert "no scena/IR/EffectiveIR/runtime semantic changes" in maintenance_text


@pytest.mark.integration
def test_scena_ir_effective_ir_pipeline_via_explain_inspect() -> None:
    chord = shutil.which("chord")
    if not chord:
        pytest.skip("chord CLI not available in PATH")

    templates: list[Path] = []
    for category in CATEGORIES:
        template_dir = PATTERN_ROOT / category / "templates"
        templates.extend(sorted(template_dir.glob("*.scena.chord"))[:1])

    assert templates, "No pattern templates found for pipeline validation"

    commands = (
        ("explain",),
        ("inspect", "scena"),
        ("inspect", "ir"),
        ("inspect", "effective-ir"),
    )
    for template in templates:
        for cmd in commands:
            proc = subprocess.run(
                [chord, *cmd, str(template)],
                cwd=REPO_ROOT,
                text=True,
                capture_output=True,
            )
            assert proc.returncode == 0, (
                f"Pipeline command failed for {template}: chord {' '.join(cmd)}\n"
                f"stdout:\n{proc.stdout}\n"
                f"stderr:\n{proc.stderr}"
            )
