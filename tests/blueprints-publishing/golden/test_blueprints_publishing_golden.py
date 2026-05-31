from __future__ import annotations

import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
PUBLISHING_ROOT = REPO_ROOT / "ecosystem" / "blueprints" / "publishing"

SECTIONS = (
    "versioning",
    "metadata",
    "governance",
    "lifecycle",
    "release-notes",
    "changelogs",
    "publishing-rules",
    "examples",
)

REQUIRED_SECTION_FILES = ("publishing.md", "README.md", "entries", "examples/usage-example.md")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_publishing_completeness_and_structure() -> None:
    assert PUBLISHING_ROOT.exists()
    for section in SECTIONS:
        section_dir = PUBLISHING_ROOT / section
        assert section_dir.exists(), f"Missing section directory: {section}"
        for rel in REQUIRED_SECTION_FILES:
            assert (section_dir / rel).exists(), f"Missing required file in {section}: {rel}"


def test_publishing_determinism_and_cross_links() -> None:
    for section in SECTIONS:
        publishing_text = _read(PUBLISHING_ROOT / section / "publishing.md").lower()
        readme_text = _read(PUBLISHING_ROOT / section / "README.md")
        assert "scope" in publishing_text
        assert "Cross-links" in readme_text

    root_readme = _read(PUBLISHING_ROOT / "README.md")
    assert "../README.md" in root_readme
    assert "../../scena-pattern-library/README.md" in root_readme
    assert "../../provider-capability-catalogue/README.md" in root_readme
    assert "../../agent-context-bundles/README.md" in root_readme
    assert "audit-expansion-notes.md" in root_readme


def test_publishing_governance_alignment() -> None:
    maintenance = _read(PUBLISHING_ROOT / "maintenance.md")
    assert "no changes under chord/ or chorais/" in maintenance
    assert "no scena/IR/EffectiveIR/runtime semantic changes" in maintenance


def test_metadata_schema_correctness() -> None:
    raw = _read(PUBLISHING_ROOT / "metadata" / "entries" / "publishing.schema.json")
    schema = json.loads(raw)
    assert schema["type"] == "object"
    assert isinstance(schema.get("required"), list)
    assert isinstance(schema.get("properties"), dict)
    assert "version" in schema["properties"]
    assert "determinism" in schema["properties"]
    assert "governance" in schema["properties"]
    assert "lifecycle" in schema["properties"]


def test_versioning_rules_coverage() -> None:
    versioning_entries = PUBLISHING_ROOT / "versioning" / "entries"
    required = (
        "semantic-versioning-rules.md",
        "compatibility-rules.md",
        "breaking-change-rules.md",
        "deprecation-rules.md",
        "version-negotiation-rules.md",
    )
    for rel in required:
        assert (versioning_entries / rel).exists(), f"Missing versioning rule entry: {rel}"
