from __future__ import annotations

import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
CATALOGUE_ROOT = REPO_ROOT / "ecosystem" / "provider-capability-catalogue"

SECTIONS = (
    "capabilities",
    "examples",
    "governance",
    "lifecycle",
    "metadata",
    "provider-capability-map",
    "providers",
)

REQUIRED_SECTION_FILES = ("catalogue.md", "README.md", "entries", "examples/usage-example.md")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_catalogue_completeness_and_structure() -> None:
    assert CATALOGUE_ROOT.exists()
    for section in SECTIONS:
        section_dir = CATALOGUE_ROOT / section
        assert section_dir.exists(), f"Missing section directory: {section}"
        for rel in REQUIRED_SECTION_FILES:
            assert (section_dir / rel).exists(), f"Missing required file in {section}: {rel}"


def test_catalogue_determinism_and_cross_links() -> None:
    for section in SECTIONS:
        text = _read(CATALOGUE_ROOT / section / "catalogue.md").lower()
        readme = _read(CATALOGUE_ROOT / section / "README.md")
        assert "scope" in text
        assert "Cross-links" in readme
    root_readme = _read(CATALOGUE_ROOT / "README.md")
    assert "../blueprints/README.md" in root_readme
    assert "../scena-pattern-library/README.md" in root_readme
    assert "../agent-context-bundles/README.md" in root_readme


def test_catalogue_governance_alignment() -> None:
    maintenance = _read(CATALOGUE_ROOT / "maintenance.md")
    assert "no changes under chord/ or chorais/" in maintenance
    assert "no scena/IR/EffectiveIR/runtime semantic changes" in maintenance


def test_metadata_schema_correctness() -> None:
    schema_paths = (
        CATALOGUE_ROOT / "metadata" / "entries" / "provider.schema.json",
        CATALOGUE_ROOT / "metadata" / "entries" / "capability.schema.json",
        CATALOGUE_ROOT / "metadata" / "entries" / "mapping.schema.json",
    )
    for schema_path in schema_paths:
        raw = _read(schema_path)
        data = json.loads(raw)
        assert data["type"] == "object"
        assert isinstance(data.get("required"), list)
        assert isinstance(data.get("properties"), dict)
