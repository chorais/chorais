from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
BUNDLE_ROOT = REPO_ROOT / "ecosystem" / "agent-context-bundles"

BUNDLES = (
    "scena",
    "ir",
    "effective-ir",
    "persona",
    "capability",
    "provider",
    "runtime-contract",
    "governance",
    "blueprints",
    "audit",
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_minimal_bundle_presence() -> None:
    assert BUNDLE_ROOT.exists()
    for bundle in BUNDLES:
        assert (BUNDLE_ROOT / bundle).exists(), f"Missing bundle directory: {bundle}"


def test_structural_smoke() -> None:
    for bundle in BUNDLES:
        bundle_dir = BUNDLE_ROOT / bundle
        assert (bundle_dir / "bundle.md").exists()
        assert (bundle_dir / "README.md").exists()


def test_ingestion_readiness() -> None:
    index_text = _read(BUNDLE_ROOT / "README.md")
    taxonomy_text = _read(BUNDLE_ROOT / "taxonomy.md")
    usage_text = _read(BUNDLE_ROOT / "usage.md")
    maintenance_text = _read(BUNDLE_ROOT / "maintenance.md")

    assert "Bundle Categories" in index_text
    assert "Bundle taxonomy" in index_text
    assert "Bundle usage guide" in index_text
    assert "Bundle maintenance guide" in index_text
    assert "Ingestion Model" in taxonomy_text
    assert "Selection Steps" in usage_text
    assert "Update Workflow" in maintenance_text
