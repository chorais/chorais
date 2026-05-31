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

REQUIRED_FILES = ("bundle.md", "README.md", "curated-artifacts.md", "examples/usage-example.md")

REQUIRED_BUNDLE_TOPICS = {
    "scena": ("scena syntax summary", "scena metadata rules", "scena lifecycle overview", "scena -> IR pipeline"),
    "ir": ("IR structure summary", "IR field taxonomy", "IR determinism rules"),
    "effective-ir": (
        "EffectiveIR structure summary",
        "transformation notes",
        "determinism rules",
    ),
    "persona": (
        "persona syntax summary",
        "persona routing rules",
        "persona/capability binding rules",
    ),
    "capability": ("capability syntax summary", "binding rules", "lane rules"),
    "provider": ("provider syntax summary", "binding rules", "lane rules"),
    "runtime-contract": (
        "evaluator -> runtime contract",
        "runtime invariants",
        "persona enforcement rules",
    ),
    "governance": ("governance invariants", "tranche rules", "ADR index", "determinism rules"),
    "blueprints": ("blueprint taxonomy", "blueprint usage", "blueprint audit summary"),
    "audit": (
        "audit prompt summary",
        "audit report template summary",
        "audit CI rules",
        "audit determinism rules",
    ),
}


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_bundle_structure_and_completeness() -> None:
    assert BUNDLE_ROOT.exists()
    for bundle in BUNDLES:
        bundle_dir = BUNDLE_ROOT / bundle
        assert bundle_dir.exists(), f"Missing bundle dir: {bundle}"
        for rel in REQUIRED_FILES:
            assert (bundle_dir / rel).exists(), f"Missing required file in {bundle}: {rel}"


def test_bundle_content_requirements_present() -> None:
    for bundle, required_topics in REQUIRED_BUNDLE_TOPICS.items():
        text = _read(BUNDLE_ROOT / bundle / "bundle.md")
        for topic in required_topics:
            assert topic in text, f"Missing topic '{topic}' in {bundle}/bundle.md"


def test_bundle_determinism_markers_and_cross_links() -> None:
    for bundle in BUNDLES:
        bundle_text = _read(BUNDLE_ROOT / bundle / "bundle.md")
        readme_text = _read(BUNDLE_ROOT / bundle / "README.md")
        assert "Determinism" in bundle_text, f"Determinism marker missing in {bundle}/bundle.md"
        assert "Cross-links" in readme_text, f"Cross-links section missing in {bundle}/README.md"


def test_bundle_governance_alignment() -> None:
    maintenance_text = _read(BUNDLE_ROOT / "maintenance.md")
    assert "deterministic" in maintenance_text
    assert "Do not include runtime/compiler implementation code." in maintenance_text
    assert "Do not include secrets" in maintenance_text
