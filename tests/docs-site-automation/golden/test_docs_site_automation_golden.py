from __future__ import annotations

import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
AUTOMATION_ROOT = REPO_ROOT / "docs" / "site-automation"

SECTIONS = (
    "navigation",
    "indexing",
    "cross-linking",
    "versioning",
    "publishing",
    "diagrams",
    "metadata",
    "governance",
    "examples",
)

REQUIRED_SECTION_FILES = ("automation.md", "README.md", "entries", "examples/usage-example.md")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_automation_completeness_and_structure() -> None:
    assert AUTOMATION_ROOT.exists()
    for section in SECTIONS:
        section_dir = AUTOMATION_ROOT / section
        assert section_dir.exists(), f"Missing section directory: {section}"
        for rel in REQUIRED_SECTION_FILES:
            assert (section_dir / rel).exists(), f"Missing required file in {section}: {rel}"


def test_automation_determinism_and_cross_links() -> None:
    for section in SECTIONS:
        automation_text = _read(AUTOMATION_ROOT / section / "automation.md").lower()
        readme_text = _read(AUTOMATION_ROOT / section / "README.md")
        assert "scope" in automation_text
        assert "Cross-links" in readme_text

    root_readme = _read(AUTOMATION_ROOT / "README.md")
    assert "../../ecosystem/blueprints/README.md" in root_readme
    assert "../../ecosystem/scena-pattern-library/README.md" in root_readme
    assert "../../ecosystem/provider-capability-catalogue/README.md" in root_readme
    assert "../../ecosystem/agent-context-bundles/README.md" in root_readme
    assert "../../ecosystem/blueprints/publishing/README.md" in root_readme
    assert "audit-expansion-notes.md" in root_readme


def test_automation_governance_alignment() -> None:
    maintenance = _read(AUTOMATION_ROOT / "maintenance.md")
    assert "no changes under chord/ or chorais/" in maintenance
    assert "no scena/IR/EffectiveIR/runtime semantic changes" in maintenance


def test_metadata_schema_correctness() -> None:
    schemas = (
        AUTOMATION_ROOT / "metadata" / "entries" / "docs-site.schema.json",
        AUTOMATION_ROOT / "indexing" / "entries" / "index.schema.json",
        AUTOMATION_ROOT / "versioning" / "entries" / "version.schema.json",
        AUTOMATION_ROOT / "publishing" / "entries" / "publish.schema.json",
        AUTOMATION_ROOT / "diagrams" / "entries" / "diagram.schema.json",
    )
    for schema_path in schemas:
        raw = _read(schema_path)
        data = json.loads(raw)
        assert data["type"] == "object"
        assert isinstance(data.get("required"), list)
        assert isinstance(data.get("properties"), dict)


def test_versioning_rules_coverage() -> None:
    versioning_entries = AUTOMATION_ROOT / "versioning" / "entries"
    required = (
        "docs-site-versioning-rules.md",
        "version-negotiation-rules.md",
        "compatibility-rules.md",
        "version.schema.json",
    )
    for rel in required:
        assert (versioning_entries / rel).exists(), f"Missing versioning entry: {rel}"
