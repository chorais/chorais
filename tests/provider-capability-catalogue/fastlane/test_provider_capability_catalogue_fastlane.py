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


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_minimal_catalogue_presence() -> None:
    assert CATALOGUE_ROOT.exists()
    for section in SECTIONS:
        assert (CATALOGUE_ROOT / section).exists(), f"Missing section directory: {section}"


def test_structural_smoke() -> None:
    for section in SECTIONS:
        section_dir = CATALOGUE_ROOT / section
        assert (section_dir / "catalogue.md").exists()
        assert (section_dir / "README.md").exists()
        assert (section_dir / "entries").exists()


def test_ingestion_readiness() -> None:
    index_text = _read(CATALOGUE_ROOT / "README.md")
    taxonomy_text = _read(CATALOGUE_ROOT / "taxonomy.md")
    usage_text = _read(CATALOGUE_ROOT / "usage.md")
    maintenance_text = _read(CATALOGUE_ROOT / "maintenance.md")
    assert "Catalogue Categories" in index_text
    assert "Catalogue Rules" in index_text
    assert "Domain Model" in taxonomy_text
    assert "Workflow" in usage_text
    assert "Maintenance Rules" in maintenance_text


def test_deterministic_file_discovery() -> None:
    files = sorted(str(p.relative_to(CATALOGUE_ROOT)) for p in CATALOGUE_ROOT.rglob("*") if p.is_file())
    assert files == sorted(files)
