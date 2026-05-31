"""Documentation ingestion stability tests for X.8 scena documentation set.

Validates that scena docs remain aligned to ADR-0058 and canonical X.8 contracts.
"""

from __future__ import annotations

from pathlib import Path
import re


REPO_ROOT = Path(__file__).resolve().parents[2]

DIAGRAM_DOC = REPO_ROOT / "docs/diagrams/x8-scena-registry-storage-architecture-diagram.md"
RETENTION_ADR = REPO_ROOT / "docs/adr/0059-scena-retention-policy-specification.md"
INGESTION_SPEC = REPO_ROOT / "docs/specs/runtime/scena-creation-ingestion-materialization-spec.md"
ADR_0058 = REPO_ROOT / "docs/adr/0058-scena-lifecycle-contract.md"

TARGET_DOCS = [DIAGRAM_DOC, RETENTION_ADR, INGESTION_SPEC]


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_target_docs_exist() -> None:
    for path in [*TARGET_DOCS, ADR_0058]:
        assert path.exists(), f"Missing required document: {path}"


def test_docs_have_basic_headers() -> None:
    for path in TARGET_DOCS:
        body = _text(path)
        assert body.startswith("# "), f"Document must start with a title: {path}"
        assert "Status:" in body, f"Document must include Status header: {path}"
        assert "References:" in body or "Reference:" in body, f"Document must include references: {path}"


def test_docs_reference_adr_0058() -> None:
    for path in TARGET_DOCS:
        body = _text(path)
        assert "ADR-0058" in body, f"Document must reference ADR-0058: {path}"


def test_docs_delegate_lifecycle_semantics() -> None:
    delegation_markers = (
        "not duplicated",
        "not restated",
        "without redefining lifecycle semantics",
        "delegated to ADR-0058",
        "remain governed by ADR-0058",
        "defined by ADR-0058",
    )
    for path in TARGET_DOCS:
        body = _text(path)
        assert any(marker in body for marker in delegation_markers), (
            f"Document must explicitly delegate lifecycle semantics to ADR-0058: {path}"
        )


def test_canonical_terms_present_across_doc_set() -> None:
    corpus = "\n".join(_text(path) for path in TARGET_DOCS)
    required_terms = (
        "RegistryEntry",
        "metadata_extensions",
        "capabilities_contract",
        "governance_contract",
        "security_contract",
        "precedence_contract",
        "federation_contract",
    )
    for term in required_terms:
        assert term in corpus, f"Missing canonical term in doc set: {term}"


def test_each_doc_has_diagnostic_domain_references() -> None:
    pattern = re.compile(r"X7C(?:xx|\d{1,2}|\d+x)|X76(?:xx|\d{1,2}|\d+x)")
    for path in TARGET_DOCS:
        body = _text(path)
        assert pattern.search(body), f"Missing X7Cxx/X76xx diagnostic references: {path}"


def test_each_doc_mentions_determinism_or_replay_safety() -> None:
    for path in TARGET_DOCS:
        body = _text(path).lower()
        assert (
            "deterministic" in body or "replay-safe" in body or "replay safety" in body
        ), f"Missing deterministic/replay-safe language: {path}"


def test_diagram_doc_requirements() -> None:
    body = _text(DIAGRAM_DOC)
    for required in (
        "ScenaRegistry",
        "HOT Tier",
        "WARM Tier",
        "COLD Tier",
        "promote_scena",
        "Governance evaluator",
        "Security evaluator",
        "Precedence evaluator",
        "Replay sealing",
        "Runtime create_scena API",
        "Workspace scena manifest loader",
        "Stdlib scena manifest loader",
        "Plugin scena entry-point loader",
        "RegistryEntry",
        "ScenaStoredArtifact",
    ):
        assert required in body, f"Diagram doc missing required element: {required}"


def test_retention_adr_requirements() -> None:
    body = _text(RETENTION_ADR)
    for required in (
        "Retention Policy Configuration Model",
        "Default Retention Windows",
        "Workspace-Scoped Overrides",
        "Governance-Visible Retention Metadata",
        "Diagnostic Conditions",
        "Replay sealing",
        "Governance posture",
        "Security posture",
        "Precedence",
        "Federation",
        "ACTIVE",
        "GREEN_END",
        "FAILED",
        "ARCHIVED",
    ):
        assert required in body, f"Retention ADR missing required section/content: {required}"


def test_ingestion_spec_requirements() -> None:
    body = _text(INGESTION_SPEC)
    for required in (
        "## A. Scena Creation and Ingestion Flow Diagram",
        "## B. Canonical Ingestion Pseudocode",
        "## C. Materialization Policy Table",
        "parse",
        "validate",
        "construct",
        "register",
        "materialize",
        "ScenaRegistry.ingest_scena",
        "scena_lifecycle_contract=inject_from_ADR_0058(parsed)",
    ):
        assert required in body, f"Ingestion spec missing required element: {required}"

    lowered = body.lower()
    assert (
        "attach metadata" in lowered or "attach canonical metadata" in lowered
    ), "Ingestion spec missing metadata attachment step"


def test_no_authoritative_lifecycle_redefinition() -> None:
    # Heuristic: if lifecycle state names are present, doc must explicitly defer to ADR-0058.
    lifecycle_tokens = ("PENDING", "ACTIVE", "FAILED", "GREEN_END", "ARCHIVED", "PURGED")
    for path in TARGET_DOCS:
        body = _text(path)
        has_states = any(token in body for token in lifecycle_tokens)
        if has_states:
            assert "ADR-0058" in body, f"Lifecycle mention must defer to ADR-0058: {path}"
            assert (
                "not duplicated" in body
                or "not restated" in body
                or "without redefining lifecycle semantics" in body
                or "delegated to ADR-0058" in body
                or "remain governed by ADR-0058" in body
                or "defined by ADR-0058" in body
            ), f"Lifecycle mention must not be authoritative in this doc: {path}"
