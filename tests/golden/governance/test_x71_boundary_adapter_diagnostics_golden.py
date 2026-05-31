from __future__ import annotations

import json

from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    attach_boundary_metadata,
    construct_registry_entry,
    validate_registry_entry,
)


def test_x71_boundary_diagnostics_are_deterministic() -> None:
    entry = construct_registry_entry(
        {"name": "adapter", "version": "1.0.0"},
        BoundaryContext(
            boundary="golden",
            category="provider",
            namespace="workspace",
            source="test",
        ),
    )
    entry = attach_boundary_metadata(
        entry,
        BoundaryContext(
            boundary="golden",
            category="provider",
            namespace="workspace",
            source="test",
            metadata={
                "version_contract": {"schema_version": "broken"}
            },
        ),
    )

    diagnostics = validate_registry_entry(entry)
    payload = [
        {
            "code": d.code,
            "entry_id": d.entry_id,
            "message": d.message,
            "severity": d.severity,
        }
        for d in diagnostics
    ]

    rendered = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    expected = (
        '[{"code":"version.contract_violation","entry_id":"adapter","message":"schema_version '
        'must follow major.minor.patch","severity":"warning"}]'
    )
    assert rendered == expected
