# ECOS-E-FC-005 — Memory Ownership Report

**Work Unit:** ECOS-E-FC-005 — Execution Memory Boundary Assessment
**Assessment Area:** F-4 Ownership Model
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Authority:** figurativelycthulhu (closure reserved)

---

## Ownership by Candidate

| Candidate | Owns memory today? | Evidence |
|---|---|---|
| **Execution** | **The buffer — yes, absolutely.** `ExecutionContext.memory_state` is execution-private, deep-copied with the context, invisible to peers. Provider records — no (execution identity never reaches them). Scope store — no (process-global). | context.py L475/L547; E:8B P-B1 |
| **Scena** | No surface. `scena_context` exists in the execution context but no memory component is keyed to it. | INV-8B-1 |
| **Persona** | Partially — by *labelling*. Writeback entries carry `persona` (`name@version`) as a field; retrieval rules are persona-declared. But labelling is not ownership: nothing restricts another persona from reading or overwriting the same provider records (E:8B P-B2). | memory/runtime.py entry construction |
| **Provider** | The **stored bytes** — yes. Once written, the provider owns persistence and substrate semantics (upsert, durability, partitioning). It owns nothing about meaning, visibility, or lifecycle policy. | E:8A validation |
| **Namespace** | The **partition** — de-facto. The declaration config (prefix/collection/db-file) is the only isolation boundary; it is operator-configured, unnamed as a concept, and unobserved as a space. | E:8B Namespace Report |
| **Deployment** | The **declaration and substrate selection** — via the FC-003A ownership model (deployment owns supplied values) extended by E:8B (memory space = declaration config). | FC-003A; E:8B |

## The Ownership Gap (MEM-3 core finding)

Ownership is layered but discontinuous:

```
Execution  ──owns──▶  in-execution buffer        (private, dies with run)
Process    ──owns──▶  stage-executor scope store (governed, process-global)
Deployment ──owns──▶  declaration + namespace    (partition boundary)
Provider   ──owns──▶  stored records             (execution-blind)
              ✕
        NOBODY owns: the record's producer identity,
                     the promotion of execution memory into
                     persisted memory,
                     or the lifecycle bridging the layers
```

The gap between "execution owns its buffer" and "provider owns its bytes"
has **no owner**: no component is responsible for attributing a persisted
record to the execution that produced it, for deciding when execution
memory becomes provider memory, or for governing re-entry. The bridge
attempts it and is broken (Bridge Report); the stage-executor family does
not attempt it.

## Observed Versus the FC-003A Normative Model

FC-003A's normative ownership chain (Provider owns requirements /
Deployment owns values / Admission owns validation / Runtime owns
execution) is fully realised for **configuration**. FC-005's finding is
that it is **not yet realised for memory content**: "Runtime owns
execution" stops at the buffer; nothing extends ownership of *memory
content* across the boundary.

## Advisory Recommendation (consumers: E:8C/8D/8E)

- The discontinuity is bridgable with existing mechanisms: entry
  `metadata` (provider side) and `request_id`/`scena_context` (runtime
  side) — consistent with E:8B R-1/R-4. Attribution would give the record
  a producer-owner without architecture change.
- Scena-level and persona-level ownership, if adopted, would require
  declared surfaces (they do not exist today) — a model decision for the
  authority with E:8C as the natural consumer.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| MEM-3 | Ownership identified | ✅ Six candidates assessed; layered-but-discontinuous model documented; boundary-lifecycle ownership gap identified |

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.
