# ECOS-E:10 — Capability Verification Model Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-1 (Capability Verification Model)

## Problem

ADR-0114 establishes what providers may declare. It does not establish how a
declaration earns trust. Today a backend's `capabilities()` mapping is a
self-description: nothing in the platform distinguishes a claim that is
pinned by tests from a claim that has never been observed. This report
defines the verification model — the taxonomy, states, criteria, workflow
and governance by which a capability claim moves from declared to trusted.

## Verification taxonomy (VER-1)

Four verification classes, each answering a different question:

| Class | Question | Method |
|---|---|---|
| V-D Declaration consistency | Does the declaration match the code that produces it? | Source inspection + declaration-pinning tests |
| V-B Behavioural | Does the claimed behaviour work when exercised? | Test evidence exercising the capability |
| V-Du Durability | Does data survive the claimed scope (restart / deployment / time)? | Deployment and operational evidence — **tests cannot prove durability** |
| V-C Condition reachability | Under what configuration/deployment condition is the capability reachable? | Configuration evidence against declared conditions |

Class V-C exists because declared capability vs reachable capability
diverges at deployment level — confirmed precedent in the AI family
(ECOS-I-CR-004: E:2 determination adopts capability conditions —
model / configuration / deployment scopes — as declaration content). The
memory-family analogue is Redis `persistence:"configurable"`: one provider
spans ephemeral → durable by configuration (CED-13). [Evidence: Source Code
— backend declaration strings; Configuration — CED-13 recorded pressures]

## Verification states (VER-2)

```
Unverified
  → Self-Declared        (claim exists; no counter-evidence)
  → Declaration-Pinned   (V-D: a test asserts the declaration's shape)
  → Demonstrated         (V-B: a test exercises the behaviour)
  → Verified             (V-B + V-Du/V-C: exercised AND scope-proven)
Misadvertised            (declaration contradicts behaviour)
Unsupported              (capability absent from protocol/backend)
Unverifiable             (no admissible evidence class exists yet)
```

Derivation note (ADR-0114 Determination 6): Replay-Survivable is a Class D
derived property. It is never *verified as a claim* — it is *computed* from
identity carriage + boundary selection + provider durability. Verification
of its inputs is the only path to a verified derived value.

## Verification criteria (VER-3)

- A claim reaches Declaration-Pinned only via an automated test that would
  fail if the declaration drifted. Precedent exists:
  `tests/unit/test_ecose8a_reference_memory_providers.py:592-603` asserts
  storage kinds and `supports_vector_search` values for SQLite/Redis/Qdrant.
  [Evidence: Test]
- A claim reaches Demonstrated only via an automated test exercising the
  capability end-to-end. Precedents: golden read/write with persona
  namespaces (`tests/mvp/memory/test_memory_read_write_golden_x1322.py`),
  deterministic Faiss top-k (`test_memory_vector_search_golden_x1322.py`),
  write-gate consumption (`tests/mvp/scena/test_scena_memory_policy_golden_x113.py:40-44`).
  [Evidence: Test]
- A claim reaches Verified only when durability/continuity scope is proven
  by deployment or operational evidence. No memory claim currently meets
  this bar. [Evidence: Source Code — absence of durability test machinery
  in `chorais/memory/**`]
- Misadvertisement is detected by any V-D or V-B check contradicting the
  declaration. Precedent: Faiss `index:"faiss-compatible"` (E:9 INV-9-6).
  Admission-time misadvertisement diagnostics (ADR-0114 Determination 2)
  are the enforcement seam. [Evidence: Source Code]

## Verification workflow (VER-4)

Discover claim → classify (V-D/V-B/V-Du/V-C) → attach evidence (per the
Operational Evidence Model) → promote state → record in the capability
trust audit. The workflow is evidence-ledger-driven, not runtime-enforced:
it produces the trust audit artefact, which authority and consumers read.

## Verification governance (VER-5)

- Verification is a governance activity, not a provider obligation.
  Providers declare (ADR-0114); the programme verifies (this model).
- Verification never expands semantics (C-1 of E:9): a verified claim means
  the same thing as an unverified claim — only its trust differs.
- Verification outcomes feed the maturity ladder (Capability Maturity
  Model Report) and are re-run on every provider evolution event
  (Provider Evolution Model Report).
- Unverifiable is a legal, permanent state. Capability absence and
  verification absence must both remain expressible (E:9 finding accepted
  by authority: no provider supports the complete capability set).

## Constraint compliance

No protocol change. No capability-model change. Providers remain
context-free. Boundary semantics untouched. This report recommends a
governance model only; implementation of verification machinery is
implementation-sweep work (E:11+), not authorised here.
