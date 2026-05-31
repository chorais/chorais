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


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_minimal_publishing_presence() -> None:
    assert PUBLISHING_ROOT.exists()
    for section in SECTIONS:
        assert (PUBLISHING_ROOT / section).exists(), f"Missing section directory: {section}"


def test_structural_smoke() -> None:
    for section in SECTIONS:
        section_dir = PUBLISHING_ROOT / section
        assert (section_dir / "publishing.md").exists()
        assert (section_dir / "README.md").exists()
        assert (section_dir / "entries").exists()


def test_ingestion_readiness() -> None:
    index_text = _read(PUBLISHING_ROOT / "README.md")
    taxonomy_text = _read(PUBLISHING_ROOT / "taxonomy.md")
    usage_text = _read(PUBLISHING_ROOT / "usage.md")
    maintenance_text = _read(PUBLISHING_ROOT / "maintenance.md")
    assert "Publishing Categories" in index_text
    assert "Publishing Rules" in index_text
    assert "Domain Model" in taxonomy_text
    assert "Workflow" in usage_text
    assert "Maintenance Rules" in maintenance_text


def test_deterministic_file_discovery() -> None:
    files = sorted(str(p.relative_to(PUBLISHING_ROOT)) for p in PUBLISHING_ROOT.rglob("*") if p.is_file())
    assert files == sorted(files)
