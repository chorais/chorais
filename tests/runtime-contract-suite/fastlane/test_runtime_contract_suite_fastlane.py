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


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_minimal_contract_presence() -> None:
    assert CONTRACT_ROOT.exists()
    for section in SECTIONS:
        assert (CONTRACT_ROOT / section).exists(), f"Missing section directory: {section}"


def test_structural_smoke() -> None:
    for section in SECTIONS:
        section_dir = CONTRACT_ROOT / section
        assert (section_dir / "contract.md").exists()
        assert (section_dir / "invariants.md").exists()
        assert (section_dir / "metadata-schema.md").exists()
        assert (section_dir / "README.md").exists()
        assert (section_dir / "entries").exists()


def test_ingestion_readiness() -> None:
    index_text = _read(CONTRACT_ROOT / "README.md")
    taxonomy_text = _read(CONTRACT_ROOT / "taxonomy.md")
    usage_text = _read(CONTRACT_ROOT / "usage.md")
    maintenance_text = _read(CONTRACT_ROOT / "maintenance.md")
    assert "Contract Categories" in index_text
    assert "Contract Rules" in index_text
    assert "Domain Model" in taxonomy_text
    assert "Workflow" in usage_text
    assert "Maintenance Rules" in maintenance_text


def test_deterministic_file_discovery() -> None:
    files = sorted(str(p.relative_to(CONTRACT_ROOT)) for p in CONTRACT_ROOT.rglob("*") if p.is_file())
    assert files == sorted(files)
