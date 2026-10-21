# ADR-0078: EffectiveIR v2 Semantic Contract

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b2.3-effective-ir-v2-design.md | docs/design/diagrams/release-v1.0-path-b-b2.3-effective-ir-v2.mmd | docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md | docs/audit/release-v1.0-path-b-sidas.md
Status: RATIFIED (conditioned) — ratified 2026-10-16 by figurativelycthulhu (Tech Lead) at the ECOS-A ADR-0078 disposition checkpoint (see Ratification Record below). Original design status: Proposed (Path B B2.3 Design), 2026-05-31.
Date: 2026-05-31

## Context

Path B lane B2 requires a formal EffectiveIR v2 semantic contract that integrates:

- frozen EffectiveIR X.M.3 behavior and deterministic projection constraints
- B2.2 IR v2 metadata/determinism/error/distributed contracts
- B2.1 scena semantics and lowering expectations
- evaluator/runtime metadata and replay/debug boundary obligations
- B1.3/B1.3.1 canonical error and distributed determinism requirements

Without an explicit ADR, EffectiveIR semantics risk drift across projection, metadata propagation, determinism evidence, and distributed/replay surfaces.

## Decision

Adopt EffectiveIR v2 Semantic Contract as the canonical B2.3 design baseline.

EffectiveIR v2 defines:

1. Canonical EffectiveIR node family model.
2. Canonical metadata, persona, capability, distributed, determinism, and error envelopes.
3. Deterministic projection, ordering, tie-break, identity, digest, and replay-equivalence rules.
4. Canonical EffectiveIR error family model for projection and metadata propagation boundaries.
5. Distributed lineage and replay marker semantics for EffectiveIR surfaces.
6. IR -> EffectiveIR v2 projection invariants and compatibility obligations.
7. SIDAS-B B2.3 audit expansion and test obligations.

## Scope and Boundaries

In scope:

- EffectiveIR v2 semantic contract and invariants
- EffectiveIR metadata/determinism/error/distributed contracts
- IR -> EffectiveIR projection contract formalization
- audit/test planning obligations

Out of scope:

- implementation code changes in IR/effective builders or runtime
- grammar or parser changes
- Path A lock modifications
- ecosystem/network dependency introduction

## Consequences

Positive:

- strengthens semantic continuity between IR v2 and runtime/evaluator boundaries
- reduces projection and metadata drift risk
- formalizes EffectiveIR-specific determinism and distributed semantics obligations

Trade-offs:

- expanded audit/test burden in follow-on implementation tranches
- stricter metadata completeness and deterministic evidence requirements

Risks:

- interpretation drift if EffectiveIR v2 is treated as shape mutation instead of compatibility refinement
- distributed lineage semantics misuse without deterministic ordering discipline

Mitigations:

- explicit compatibility-first constraints in B2.3 design
- explicit invariant set for node shape, ordering, metadata, errors, and distributed semantics
- mandatory SIDAS-B B2.3 audit outputs

## Alternatives Considered

1. Defer EffectiveIR v2 design until runtime implementation tranche.
- Rejected: increases cross-boundary drift risk.

2. Fold EffectiveIR obligations into B2.2 IR v2 only.
- Rejected: projection target requires dedicated semantic authority.

3. Introduce greenfield EffectiveIR shape redesign in B2.3.
- Rejected: incompatible with X.M.3 compatibility posture.

## Governance and Compliance Notes

- ADR-0078 is design-only and within Path B authority.
- No Path A surfaces are modified.
- Runtime and compiler contract suites remain normative.
- No ecosystem/network integrations are introduced.

## Determinism Notes

EffectiveIR v2 determinism requires:

- stable deterministic projection order
- stable tie-break and identity normalization
- canonical metadata ordering
- stable digest and replay-equivalence surfaces

No branch may depend on wall-clock/random/environmental nondeterminism.

## SIDAS-B Integration Notes

ADR-0078 expands SIDAS-B with B2.3 audit surfaces for:

- EffectiveIR v2 node-family structural audit
- EffectiveIR v2 metadata audit
- EffectiveIR v2 projection audit
- EffectiveIR v2 determinism audit
- EffectiveIR v2 error semantics audit
- EffectiveIR v2 distributed semantics audit

## Implementation Follow-on

B2.3 is design-only.

Implementation is deferred to subsequent B2 tranches, including EffectiveIR enforcement and downstream projection/runtime integration work, which must preserve ADR-0078 invariants unless superseded by approved ADR.

## B2.4 Implementation Record

Status update: Implemented for Path B B2.4 Compiler Pipeline v2.

Implemented compiler-only modules:

- `chord/pipeline_v2/types.py`
- `chord/pipeline_v2/errors.py`
- `chord/pipeline_v2/ordering.py`
- `chord/pipeline_v2/lowering.py`
- `chord/pipeline_v2/projection.py`
- `chord/pipeline_v2/semantic_projection.py`
- `chord/pipeline_v2/handoff.py`
- `chord/pipeline_v2/pipeline.py`

Implemented capabilities:

- deterministic Scena -> IR v2 lowering
- deterministic IR v2 -> EffectiveIR v2 projection
- deterministic EffectiveIR v2 -> semantic scena projection
- deterministic metadata/persona/capability/distributed propagation
- deterministic digest and replay-equivalence surfaces
- deterministic canonical error envelope emission at lowering and projection boundaries
- scena-evaluator and evaluator-runtime handoff envelope construction

## B2.4 Determinism Notes

Determinism implementation includes:

- canonical JSON normalization and lexical key ordering
- stable stage/invocation/transition ordering vectors
- stable metadata digest, ordering digest, and semantic digest surfaces
- repeated-run equivalence validated by B2.4 tests

## B2.4 Distributed Semantics Notes

Distributed semantics implementation includes deterministic propagation of:

- partition lineage
- lease lineage
- commit lineage
- reconcile lineage
- replay collector lineage

Distributed metadata is preserved through lowering, projection, and evaluator-runtime handoff envelopes.

## B2.4 Replay and Digest Notes

Replay and digest surfaces include:

- semantic digest
- ordering digest
- metadata digest
- transition-vector digest

These surfaces are propagated in evaluator-runtime metadata to support deterministic replay/debug contract checks.

## B2.4 Validation Evidence

- `pytest tests/unit/test_compiler_pipeline_v2_b24.py -q` -> 10 passed

## B2.4.1 Fix-Forward Record

Status update: Implemented for Path B B2.4.1 Compiler Pipeline v2 Fix-Forward.

Implemented deltas:

- expanded canonical error-family coverage across IR v2, EffectiveIR v2, and scena semantic boundaries used by compiler pipeline v2
- added explicit persona/capability invariant enforcement during EffectiveIR v2 -> semantic scena projection
- deepened B2.4 contract-compliance suite to validate envelope semantics, determinism fields, replay digests, and deterministic rejection envelopes

Updated validation evidence:

- `pytest tests/unit/test_compiler_pipeline_v2_b24.py -q` -> 20 passed

## Ratification Record (2026-10-16)

**Authority gate:** figurativelycthulhu (Tech Lead), ruling of 2026-10-16 at the ECOS-A ADR-0078 disposition checkpoint — decision form: `.fugue/history/ECOS-ecosystem-expansion/ECOS-A/ADR-0078-DISPOSITION-BRIEFING.md` §9 (item 1 Posture A; item 2 digest option (b); item 3 merger defect into implementation register; item 4 fabricated-default option (ii); items 5–6 companion rulings; item 7 hold lift — all confirmed). Ratification material: `.fugue/history/ECOS-ecosystem-expansion/ECOS-A/WU3-ADR-0078-RATIFICATION-PACKAGE.md` (ECOS-A WU-3, prepared 2026-10-15). The as-found v2 surface was ruled unacceptable as an authority surface (type erosion, field loss, vocabulary divergence, predicate-blind digests, merge-evidence loss — package §3/§4/§5/§7); ratification is conditioned, not permissive of defective implementation.

1. ADR-0078 is **RATIFIED as the EffectiveIR v2 semantic contract**, as the L2/L3
   projection-and-envelope layer **CONSUMING ADR-0094** (Unified Stage & Action
   Semantic Contract, filed 2026-10-15). It does not supersede ADR-0094,
   ADR-0074, or ADR-0077.

2. **Ratification conditions (binding on all implementation WUs; drawn from the
   ECOS-A WU-3 ratification package):**
   - **C1. Lossless v2 type model** — every L1 field carried, or an explicit
     hashed projection record per dropped field; no silent dropping (X1).
   - **C2. Vocabulary convergence** — invocation kinds `{tool, persona, cluster,
     memory, custom}` (G3; provider stays binding material); transition
     mapping applied at L2 exactly once; predicates closed to
     `{always, conditional, error}` at L3; `target_stage` naming converges.
   - **C3. Merge reliance recorded** — fragment merge remains L1-authoritative
     (`chord/lowering/scena_merge.py`); merge evidence (`merge_report`,
     `conflicts`, `inheritance_traces`, `origins`) preserved into L2.
   - **C4. Digest posture** — digests over L1-authoritative forms; transition
     vector carries predicate + priority; ordering digest hashes the
     authored-order derivation.
   - **C5. Raising-fidelity fixes excluded per G4** (A7/A8/X3 remain future
     authority events); XM-8 pins and HITL-3 sentinel untouched.

3. Until conditions C1–C4 are evidenced by implementation, pipeline_v2 remains
   non-authoritative for contract purposes (G2 posture continues), and
   `chord/ir/types.py` remains the semantic authority.

4. No Path A surfaces are modified by ratification itself; implementation
   follows the ECOS hold-and-lift process. **Implementation hold status: LIFTED
   2026-10-16** by separate recorded authority decision (hold review, decision
   form item 7) — implementation WUs are commissionable against C1–C5.

5. **Checkpoint rulings recorded with this ratification (2026-10-16):**
   - **Digest terminal posture — v2-erasure-free carriers, then digest-over-v2**
     (decision-form item 2, option b). Once C1 lands, digest-over-v2 coincides
     with the L1-authoritative digest; a dual L1-digest adapter strategy is
     **not adopted** (single definition surface).
   - **Legacy-merger defect** (`chord/lowering/scena_merge.py:201, 226–233`
     shallow-copy in-place mutation of the last fragment's
     metadata/providers/memory/safety; duplicated `merge_report` block
     `:211–222`; duplicate-name last-wins `:195` undocumented) — **confirmed as
     a known implementation defect: tracked in the implementation WU register,
     remediation held for implementation, not a ratification blocker**
     (decision-form item 3).
   - **Fabricated-default provenance — hashed projection records** (option ii,
     decision-form item 4): the DA envelope defaults (persona/capability/
     distributed/determinism) record authored-absence via the same hashed
     projection-record mechanism as C1; the `derived: true` marker alternative
     is **not adopted**.
   - **Companion ruling — providers dialect** (decision-form item 5, taken at
     this checkpoint): providers are **binding/routing material, not invocation
     kinds**; providers remain **outside** the closed invocation-kind vocabulary
     `{tool, persona, cluster, memory, custom}` (consistent with G3 and ADR-0094
     Open Item 2). Provider-bound invocation gating moves from kind-membership
     to capability/binding material (`provider_candidates`).
   - **Companion record — ADR-0074 housekeeping** (decision-form item 6):
     ADR-0074 is **retained** — historical design authority and
     convergence-source authority; **not execution authority** (operative
     execution authority recorded at AO-3, DECOR addendum 2026-10-16). Any
     actual status-line amendment follows the normal governance path; no
     architectural question is reopened.
