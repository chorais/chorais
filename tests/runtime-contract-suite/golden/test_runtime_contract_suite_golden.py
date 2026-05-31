from __future__ import annotations

import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
CONTRACT_ROOT = REPO_ROOT / "ecosystem" / "runtime-contract-suite"

SECTIONS = (
    "scena-evaluator",
    "evaluator-runtime",
    "runtime-provider",
    "runtime-capability",
    "persona-enforcement",
    "metadata",
    "determinism",
    "error-handling",
    "replay-debug",
    "governance",
    "examples",
)

REQUIRED_SECTION_FILES = (
    "contract.md",
    "invariants.md",
    "metadata-schema.md",
    "README.md",
    "entries",
    "examples/usage-example.md",
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_contract_completeness_and_structure() -> None:
    assert CONTRACT_ROOT.exists()
    for section in SECTIONS:
        section_dir = CONTRACT_ROOT / section
        assert section_dir.exists(), f"Missing section directory: {section}"
        for rel in REQUIRED_SECTION_FILES:
            assert (section_dir / rel).exists(), f"Missing required file in {section}: {rel}"


def test_contract_determinism_and_cross_links() -> None:
    for section in SECTIONS:
        contract_text = _read(CONTRACT_ROOT / section / "contract.md").lower()
        readme_text = _read(CONTRACT_ROOT / section / "README.md")
        assert "scope" in contract_text
        assert "Cross-links" in readme_text

    root_readme = _read(CONTRACT_ROOT / "README.md")
    assert "../scena-pattern-library/README.md" in root_readme
    assert "../provider-capability-catalogue/README.md" in root_readme
    assert "../agent-context-bundles/README.md" in root_readme
    assert "../blueprints/README.md" in root_readme
    assert "../blueprints/publishing/README.md" in root_readme
    assert "../../docs/site-automation/README.md" in root_readme
    assert "audit-expansion-notes.md" in root_readme


def test_contract_governance_alignment() -> None:
    maintenance = _read(CONTRACT_ROOT / "maintenance.md")
    assert "no changes under chord or chorais" in maintenance
    assert "no scena/IR/EffectiveIR/evaluator/runtime semantic changes" in maintenance


def test_metadata_schema_correctness() -> None:
    raw = _read(CONTRACT_ROOT / "metadata" / "entries" / "runtime-contract-suite.schema.json")
    schema = json.loads(raw)
    assert schema["type"] == "object"
    assert isinstance(schema.get("required"), list)
    assert isinstance(schema.get("properties"), dict)
    assert "determinism" in schema["properties"]
    assert "governance" in schema["properties"]


def test_persona_enforcement_correctness() -> None:
    persona_dir = CONTRACT_ROOT / "persona-enforcement" / "entries"
    required = (
        "persona-isolation-rules.md",
        "persona-metadata-schema.md",
        "persona-determinism-rules.md",
        "persona-routing-invariants.md",
    )
    for rel in required:
        assert (persona_dir / rel).exists(), f"Missing persona-enforcement entry: {rel}"
