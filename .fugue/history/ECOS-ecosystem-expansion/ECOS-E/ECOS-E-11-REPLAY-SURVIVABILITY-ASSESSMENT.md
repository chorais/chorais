# ECOS-E:11 — Replay Survivability Assessment

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Assess the principal unresolved result of ECOS-E:10 — **Replay-Survivable: UNMET** — against the E:11 realisation, and produce the evidence required for that conclusion to be re-evaluated by authority.

## Baseline (ECOS-E:10 trust audit)

- Replay-Survivable: **UNMET** across all providers, because the required boundary-side identity-carriage inputs were unrealised.
- Identity inputs: **ABSENT**. Recovery evidence: **NONE**. Persistence evidence: **PARTIAL**. Replay evidence: **NONE**.

## E:11 target state

The commission set the expected post-E:11 posture: Replay-Survivable *satisfiable (where continuity conditions permit)*; identity inputs *present*; recovery, persistence and replay evidence *demonstrated*.

## Principal evidence — the commission's required sequence

`tests/memory/test_memory_boundary_replay_survivability.py:62-142` (`test_principal_replay_survivability_sequence`) proves, end to end:

```
Execution A
  → boundary-promoted memory writes (dual identity stamped at promotion)
  → persisted through FilePersistentMemoryProvider (write pipeline)
  → process terminates (runtime objects discarded; only the file store remains)
  → process recreated (fresh provider instance + fresh boundary)
  → memory restored through boundary.recover() — 3/3 records, 0 rejected
  → replay executed via deterministic selection on correlation identity
  → identity continuity verified (plan order + correlation match; execution-unique
    identity of Execution A preserved on records)
```

The sequence uses **only persisted state** across the termination boundary — the defining requirement of replay-survivability evidence.

## Assessment of the derived property

Replay-survivability remains a **derived property** (ADR-0114 Determination 6): identity carriage + boundary selection + provider durability. `assess_replay_survivability()` (`chorais/memory/boundary.py:1339-1408`) reports the three inputs as facts:

| Input | E:10 baseline | E:11 state |
|---|---|---|
| Identity carriage | ABSENT | **PRESENT** — stamped at promotion, validated at restore, exercised across write/read/persistence/recovery/replay |
| Boundary selection | unavailable (no boundary) | **AVAILABLE** — deterministic selection keyed on correlation identity |
| Provider durability | declarations unverified | **DECLARED + DEMONSTRATED** — `FilePersistentMemoryProvider` declares `restart-survivable` continuity with scoped durability conditions; demonstrated across simulated process termination (test evidence) |

Replay-survivability is now **satisfiable where continuity conditions permit**: any provider whose durability covers the replay horizon, combined with carriage-present records, can serve a replay. Whether any *specific* provider claim rises to a trusted state remains a governance determination — outside E:11 scope.

## Trust-audit re-evaluation inputs (VAL-5)

Governance-facing facts for the rerun are produced by `MemoryBoundary.governance_facts()` (`boundary.py:1178-1235`) and `assess_replay_survivability()`:

- identity facts per record (execution-unique, correlation, persona, scena);
- lifecycle state counts and transition vocabulary;
- replay facts: records carrying deterministic identity, carriage-inputs-present flag (with the ADR-0114 note that this reports carriage inputs only);
- persistence facts: records persisted;
- provider durability **declarations** (reported as declarations, never verified claims);
- verified facts-only vocabulary: the facts surface is asserted in tests to contain no trust/verification/maturity/compliance terms (`test_memory_boundary_replay_survivability.py:199-204`).

## Honest residual limitations (stated as facts)

1. **Replay-survivability remains provider-gated.** E:11 demonstrates it against the file-backed test provider under `restart-survivable` durability. No production provider has yet been assessed with populated carriage.
2. **The demonstration is test evidence (E-T), not operational evidence (E-O).** Per the E:10 evidence model, this supports L3 (Demonstrated) — no L4/L5 claim is made or implied.
3. **Replay input capture is selection-scoped.** Replay reconstructs memory *visibility*; E:11 does not capture execution-private computation state, consistent with the E:8D determination that replay is never private-state resume.
4. **Correlation identity provenance remains runtime-side.** The boundary consumes `correlation_id`; its deterministic derivation stays with the runtime context builder (ADR-0111 carriage model — boundary stamps, does not derive).

## Conclusion

The ECOS-E:10 baseline conclusion "Replay-Survivable: UNMET" was caused by absent identity-carriage inputs. E:11 implements those inputs, the boundary selection machinery, and a demonstrated persistence/recovery/replay path. **The trust-audit conclusion is now materially re-evaluatable**: the facts, evidence and demonstration required for authority to re-assess the conclusion are recorded in this tranche. Re-assessment itself is an authority act and is not performed here.
