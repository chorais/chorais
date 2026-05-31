# Restored from Fugue Archive

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Source: archive/fugue_docs/testing/runtime-fixtures-x58.md

# Runtime Fixtures X.5.8
Version: X.5.8.6

## Purpose
Document the deterministic fixture strategy for runtime governance across X.5.8.0 through X.5.8.5.

## Fixture Location
- [tests/runtime/fixtures_x58](../../tests/runtime/fixtures_x58)
- [tests/runtime_validation/test_runtime_governance_fixtures_x586.py](../../tests/runtime_validation/test_runtime_governance_fixtures_x586.py)

## Coverage Summary
- Identity, ownership, and execution identity fixtures
- Restartability, stasis, permission drift, and scena lowering fixtures
- Operational and governance failure taxonomy fixtures
- Provider capability and recursion/concurrency ceiling fixtures
- Runtime admissibility fixtures
- Runtime audit and trace overlay fixtures
- Retroactive X.5.7 alignment fixtures

## Mermaid Diagram: Scena Restart Flow
```mermaid
flowchart TD
    STASIS[Scena in Stasis]
    RESTART[Restart Triggered]
    IDCHECK[Identity Re-Validation]
    PERM[Permission Drift Check]
    ADM[Re-Admissibility Check]
    OK[Resume Execution]
    FAIL[restart_authorisation_level_changed]

    STASIS --> RESTART --> IDCHECK --> PERM --> ADM
    ADM -->|Admissible| OK
    ADM -->|Not Admissible| FAIL
```

## Mermaid Diagram: Identity Propagation
```mermaid
flowchart TD
    P[Persona]
    C[Cluster]
    A[Assembly]
    H[Chorus]
    S[Scena]

    P --> A
    C --> A
    A --> H
    H --> S
```

## Mermaid Diagram: Failure Taxonomy
```mermaid
flowchart TD
    FAIL[Runtime Failure]
    GOV[Governance Failure]
    OP[Operational Failure]
    STASIS[Stasis State]

    FAIL --> GOV
    FAIL --> OP
    FAIL --> STASIS
```

## Mermaid Diagram: Audit Flow
```mermaid
flowchart LR
    START[Execution Started]
    ADM[Admissibility Check]
    PASS[Admissible]
    FAIL[Not Admissible]
    EXEC[Execution]
    END[Execution Finished]
    ABORT[Execution Aborted]

    START --> ADM
    ADM --> PASS --> EXEC --> END
    ADM --> FAIL --> ABORT
```

## Mermaid Diagram: Stasis Flow
```mermaid
flowchart LR
    OPERR[Operational Error]
    BACKOFF[Backoff Window]
    STASIS[Runtime Stasis]
    RECHECK[Re-Admissibility]
    RESUME[Resume]
    FATAL[Fatal Governance Failure]

    OPERR --> BACKOFF --> STASIS --> RECHECK
    RECHECK -->|pass| RESUME
    RECHECK -->|fail| FATAL
```

## Mermaid Diagram: Retry Backoff Flow
```mermaid
flowchart TD
    ERR[Retryable Error]
    R1[Retry 1]
    B1[Backoff 2s]
    R2[Retry 2]
    B2[Backoff 4s]
    R3[Retry 3]
    MAX[Max Retries Exceeded]

    ERR --> R1 --> B1 --> R2 --> B2 --> R3 --> MAX
```

## Mermaid Diagram: Scena Lowering
```mermaid
flowchart TD
    RUN[Scena Running]
    LOWER[Governance Envelope Tightened]
    RECHECK[Re-Admissibility Check]
    CONT[Continue]
    FAIL[Fatal Governance Failure]

    RUN --> LOWER --> RECHECK
    RECHECK -->|admissible| CONT
    RECHECK -->|not admissible| FAIL
```

## Determinism Policy
- Fixture payloads are generated from canonical constants only.
- Bundle serialization uses sorted keys.
- Fixture bundle hash is stable across repeated runs.
- All fixture objects are JSON serializable.

## Retroactive X.5.7 Alignment
- Diagnostics include stage.
- Source provenance fields are populated.
- Gate-1 scope reflected for persona and cluster.
- EffectiveIR envelope and posture contracts aligned with X.5.7.3.
- Failure semantics aligned with X.5.7.7a.
