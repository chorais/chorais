# Scena Creation, Ingestion, and Materialization Specification

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.8.1.L
Status: Implemented
References: ADR-0058, X.8 governance posture, X.8.1 canonical registry contracts

## Scope
Define canonical ingestion mechanics for scenas:
- runtime creation
- workspace/stdlib/plugin ingestion
- registration into `ScenaRegistry`
- materialization decisions for HOT/WARM/COLD

Lifecycle semantics are delegated to ADR-0058 and not restated.

## A. Scena Creation and Ingestion Flow Diagram

```mermaid
flowchart TD
    RuntimeCreate[Runtime create_scena] --> Parse
    WorkspaceLoad[Workspace scena manifest] --> Parse
    StdlibLoad[Stdlib scena manifest] --> Parse
    PluginLoad[Plugin scena payload] --> Parse

    Parse[Parse input payload] --> Validate
    Validate[Validate structure + capabilities + canonical metadata keys] --> Gov[Governance checks]
    Validate --> Sec[Security checks]
    Validate --> Prec[Precedence checks]

    Gov --> Attach[Attach metadata_extensions + capabilities_contract]
    Sec --> Attach
    Prec --> Attach

    Attach --> Register[ScenaRegistry.ingest_scena]

    Register --> Hot{Materialize HOT?}
    Hot -->|yes| HotReg[ScenaRegistry HOT\nRegistryEntry]
    Hot -->|no| WarmCold[Serialized record\nWARM/COLD]

    WarmCold -->|promote_scena| HotReg

    HotReg --> ReplaySeal[Replay sealing surfaces]

    classDef hot fill:#d9f2e6
    classDef warm fill:#fff4cc
    class HotReg hot
    class WarmCold warm
```

## B. Canonical Ingestion Pseudocode

```text
function ingest_scena(source_payload, source_context):
    # parse
    parsed = parse_scena_payload(source_payload)

    # validate
    validate_scena_structure(parsed.config)
    validate_capabilities(parsed.capabilities)
    validate_metadata_keys(parsed.metadata_extensions)

    # governance/security/precedence checks
    governance_result = evaluate_governance(parsed, source_context)
    security_result = evaluate_security(parsed, source_context)
    precedence_result = evaluate_precedence(parsed, source_context)

    if governance_result.hard_block:
        emit_diag(code="X7C2x", category="scenas", details=governance_result.details)
        fail

    if security_result.hard_block:
        emit_diag(code="X7C3x", category="scenas", details=security_result.details)
        fail

    if precedence_result.duplicate_run_id_conflict:
        emit_diag(code="X7C4x", category="scenas", details=precedence_result.details)
        fail

    # construct canonical objects
    scena_config = build_scena_config(parsed)
    scena_caps = build_scena_capability_contract(parsed)

    # attach canonical metadata
    metadata_extensions = attach_metadata_extensions(
        governance_contract=...,
        security_contract=...,
        provenance_contract=...,
        federation_contract=...,
        precedence_contract=...,
        scena_lifecycle_contract=inject_from_ADR_0058(parsed),
        capabilities_contract=scena_caps,
    )

    # register + materialize
    tier = ScenaRegistry.ingest_scena(
        run_id=scena_config.run_id,
        adapter=scena_config,
        capabilities=scena_caps,
        metadata_extensions=metadata_extensions,
    )

    emit_diag(code="X7C0x", category="scenas", details={"run_id": run_id, "tier": tier})
    return run_id, tier
```

## C. Materialization Policy Table

| Condition | HOT Materialization | WARM Storage | COLD Storage | Promotion Allowed | Materialization Forbidden | Required Evaluators | Diagnostic Domain |
|---|---|---|---|---|---|---|---|
| Newly created runtime scena | Yes | No | No | N/A | No | Governance + Security + Precedence | X7C2x/X7C3x/X7C4x |
| Scena requires immediate execution inspection | Yes | No | No | N/A | No | Governance + Security | X7C2x/X7C3x |
| Scena ingested as non-hot candidate by policy | No | Yes | Optional | Yes via `promote_scena` | No | Governance + Precedence + Federation | X7C5x/X7C6x |
| Archived retention candidate | No | Policy-dependent | Yes if archival policy says cold | Yes via `promote_scena` | No | Governance + Security + Federation | X7C5x/X7C6x |
| Purged retention outcome | No | No | Tombstoned/archival evidence only | No | Yes | Governance + Security | X7C6x |
| Duplicate run_id ingestion attempt | No | No | No | No | Yes | Precedence + Governance | X7C4x |
| Security posture denies source trust | No | No | No | No | Yes | Security + Governance | X7C3x/X7C2x |

Notes:
- Lifecycle state and transition semantics are defined by ADR-0058.
- This table defines materialization policy behavior and evaluator obligations only.

## Canonical Contract Requirements
- `RegistryEntry` is authoritative for HOT-tier scenas.
- `metadata_extensions` must use canonical keys.
- `capabilities_contract` must be attached and validated.
- All ingestion paths must be deterministic and replay-safe.
- Diagnostics must be emitted through canonical boundary diagnostic surfaces.

## Related Documents

- [X.8.1.M — Scena Persistence Flow Diagram](../../diagrams/x8-scena-persistence-flow-diagram.md) — HOT/WARM/COLD persistence mechanics, serialization, integrity verification, and retrieval pipeline
- [ScenaRegistry Storage Architecture Diagram](../../diagrams/x8-scena-registry-storage-architecture-diagram.md) — HOT-tier storage structure and metadata flow
- [ADR-0059 — Scena Retention Policy Specification](../../adr/0059-scena-retention-policy-specification.md) — Retention windows and WARM→COLD→PURGE policy
