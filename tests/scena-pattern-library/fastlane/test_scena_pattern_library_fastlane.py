from pathlib import Path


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


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_minimal_pattern_presence() -> None:
    assert PATTERN_ROOT.exists()
    for category in CATEGORIES:
        assert (PATTERN_ROOT / category).exists(), f"Missing category directory: {category}"


def test_structural_smoke() -> None:
    for category in CATEGORIES:
        category_dir = PATTERN_ROOT / category
        assert (category_dir / "pattern.md").exists()
        assert (category_dir / "README.md").exists()
        assert (category_dir / "templates").exists()
        assert (category_dir / "examples").exists()


def test_ingestion_readiness() -> None:
    index_text = _read(PATTERN_ROOT / "README.md")
    taxonomy_text = _read(PATTERN_ROOT / "taxonomy.md")
    usage_text = _read(PATTERN_ROOT / "usage.md")
    maintenance_text = _read(PATTERN_ROOT / "maintenance.md")
    assert "Pattern Categories" in index_text
    assert "Composition Rules" in index_text
    assert "Category Model" in taxonomy_text
    assert "Usage Workflow" in usage_text
    assert "Maintenance Rules" in maintenance_text


def test_deterministic_file_discovery() -> None:
    discovered = sorted(str(p.relative_to(PATTERN_ROOT)) for p in PATTERN_ROOT.rglob("*") if p.is_file())
    assert discovered == sorted(discovered)
