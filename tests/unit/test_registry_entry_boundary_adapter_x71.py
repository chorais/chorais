from __future__ import annotations

from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    attach_boundary_metadata,
    construct_registry_entry,
    validate_registry_entry,
)


def test_construct_registry_entry_shadow_basics() -> None:
    entry = construct_registry_entry(
        {"name": "openai", "version": "1.2.0"},
        BoundaryContext(
            boundary="unit",
            category="provider",
            namespace="workspace",
            source="test",
        ),
    )

    assert entry.id == "openai"
    assert entry.category.value == "provider"
    assert entry.namespace == "workspace"

    diagnostics = validate_registry_entry(entry)
    assert diagnostics == []


def test_attach_boundary_metadata_and_shadow_validation() -> None:
    entry = construct_registry_entry(
        {"name": "adapter", "version": "1.0.0"},
        BoundaryContext(
            boundary="unit",
            category="provider",
            namespace="workspace",
            source="test",
        ),
    )

    attached = attach_boundary_metadata(
        entry,
        BoundaryContext(
            boundary="unit",
            category="provider",
            namespace="workspace",
            source="test",
            metadata={
                "version_contract": {"schema_version": "invalid"}
            },
        ),
    )

    diagnostics = validate_registry_entry(attached)
    codes = [diag.code for diag in diagnostics]
    assert "version.contract_violation" in codes
