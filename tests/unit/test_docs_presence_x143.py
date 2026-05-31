from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]


REQUIRED_DOCS = (
    "docs/runtime/overview.md",
    "docs/runtime/entrypoint.md",
    "docs/runtime/api_freeze_contract.md",
    "docs/runtime/envelopes.md",
    "docs/runtime/errors.md",
    "docs/runtime/metadata.md",
    "docs/chord/language_overview.md",
    "docs/chord/grammar_reference.md",
    "docs/chord/scena_syntax.md",
    "docs/chord/references_and_paths.md",
    "docs/chord/dotted_identifier_policy.md",
    "docs/scena/overview.md",
    "docs/scena/ir.md",
    "docs/scena/effective_ir.md",
    "docs/scena/runtime_pipeline.md",
    "docs/providers/provider_binding_v1.md",
    "docs/providers/capabilities.md",
    "docs/providers/mcp_overview.md",
    "docs/providers/mcp_envelopes.md",
    "docs/providers/mcp_error_mapping.md",
    "docs/examples/basic_scena.md",
    "docs/examples/provider_scena.md",
    "docs/examples/mcp_scena.md",
    "docs/examples/replay_inspection.md",
)


def test_x143_required_docs_exist_and_non_empty() -> None:
    missing: list[str] = []
    empty: list[str] = []

    for rel_path in REQUIRED_DOCS:
        doc_path = REPO_ROOT / rel_path
        if not doc_path.is_file():
            missing.append(rel_path)
            continue
        if not doc_path.read_text(encoding="utf-8").strip():
            empty.append(rel_path)

    assert not missing, f"Missing required docs: {missing}"
    assert not empty, f"Empty required docs: {empty}"
