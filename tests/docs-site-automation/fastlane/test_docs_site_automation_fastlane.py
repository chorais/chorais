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


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_minimal_automation_presence() -> None:
    assert AUTOMATION_ROOT.exists()
    for section in SECTIONS:
        assert (AUTOMATION_ROOT / section).exists(), f"Missing section directory: {section}"


def test_structural_smoke() -> None:
    for section in SECTIONS:
        section_dir = AUTOMATION_ROOT / section
        assert (section_dir / "automation.md").exists()
        assert (section_dir / "README.md").exists()
        assert (section_dir / "entries").exists()


def test_ingestion_readiness() -> None:
    index_text = _read(AUTOMATION_ROOT / "README.md")
    taxonomy_text = _read(AUTOMATION_ROOT / "taxonomy.md")
    usage_text = _read(AUTOMATION_ROOT / "usage.md")
    maintenance_text = _read(AUTOMATION_ROOT / "maintenance.md")
    assert "Automation Categories" in index_text
    assert "Automation Rules" in index_text
    assert "Domain Model" in taxonomy_text
    assert "Workflow" in usage_text
    assert "Maintenance Rules" in maintenance_text


def test_deterministic_file_discovery() -> None:
    files = sorted(str(p.relative_to(AUTOMATION_ROOT)) for p in AUTOMATION_ROOT.rglob("*") if p.is_file())
    assert files == sorted(files)
