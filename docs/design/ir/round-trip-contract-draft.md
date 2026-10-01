# Batch M / M.2.1 — Round-Trip Contract DRAFT (R-H Package)

- **Phase:** M.2.1 — Unified IR Pipeline (R-H)
- **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Status: DRAFT — NON-BINDING — C-Q6 REVIEW REQUIRED**
- **Authority note (C-Q6 / R-H):** round-trip contract definition remains under
  tech-lead approval authority. Per the M.2.0 ratification record: *"R-H — Round-Trip
  Contract: Not Yet Approved. Implementation authority is withheld. Approved: Creation
  of a round-trip contract draft package."* Required review artefacts — field-survival
  matrix, chain-join equivalence subset, predicate mapping contract,
  unknown-resolution notes — are below. **Nothing in this document is enforced;
  no contract test pins any clause of it yet.**
- **Evidence anchors:** `docs/design/ir/round-trip-seams.md` (S1–S8, D-1…D-12),
  `docs/design/ir/canonicality-matrix.md`, `docs/design/ir/state-of-the-union.md`,
  session log `conversation_history/HITL-3/Batch-M/session-log.md` (§14.3 R-C, §14.11–14.13).

---

## 1. Purpose and Non-Goals

**Purpose.** Define, for tech-lead review, the contract that would govern semantic
equivalence across the Chord IR lifecycle:

```text
Parse → AST → IR → Lowering → Effective → { Chain A: Hydration → RuntimeScena → ExecutionEnvelope
                                          | Chain B: ScenaAST → CanonicalScena → ExecutablePlan }
```

**Non-goals (this draft).**
- No enforcement, no contract tests, no code changes.
- No canonicality reassignment (M-S8; AF-2 stays: EffectiveIR is derived,
  load-bearing, non-canonical).
- No Chain A/Chain B re-architecture — AF-3 divergence is recorded, not repaired here.
- No claim that today's pipeline satisfies the contract: the draft states what the
  contract **would** require and where the pipeline **currently diverges**.

---

## 2. Definitions

| Term | Meaning |
|---|---|
| **Authored semantics** | What the Chord source (persona/scena/assembly/cluster file) declares — the owned truth (`chord/ir/types.py` + file declarations + `ScenaRegistry`) |
| **Survives (seam)** | The field's semantics are carried into the target carrier with equivalent meaning |
| **Drops (seam)** | The field is absent from the target carrier with no equivalent |
| **Transforms (seam)** | The field is carried in a different structural shape (recorded per row) |
| **Derived-additive** | Target-only field computed during the transition (not authored) |
| **Join-equivalent** | Two carriers of the same scena (one per chain) agree on this field's semantics |

---

## 3. Artefact 1 — Field-Survival Matrix

Rows: `ScenaEffectiveIR` field families (the common ancestor of both chains).
Columns: the load-bearing seams **S4** (IR → Effective, per-family roll-up),
**S5** (Effective → Hydration → RuntimeScena, Chain A), **S8** (Effective →
ScenaAST → CanonicalScena → ExecutablePlan, Chain B).
Legend: **S** survives · **T** transforms (shape noted) · **D** drops · **A** derived-additive
at that seam · **(g)** governance-tagged (Addendum 6 provenance).

Sources: `chord/ir/types.py` (`ScenaEffectiveIR`), `chorais/runtime/hydration.py`
(`RuntimeScena` :411–448, `RuntimeStage` :389–407), `chorais/scena/canonical.py`
(`CanonicalScena` :384–414, `CanonicalStage` :304–321), `chorais/runtime/runtime_classes.py`
(`ExecutablePlan` :440–462, `ExecutableStage` :403–421), `chorais/scena/ast.py`
(`from_effective_ir` :208–218), seam evidence in `round-trip-seams.md` §2.

| ScenaEffectiveIR family | S4 (IR→Effective) | S5 → RuntimeScena (Chain A) | S8 → CanonicalScena/Plan (Chain B) |
|---|---|---|---|
| `name`, `version`, `extends` | S | S (`scena_name`/`scena_version`/`extends` + `parent_chain`) | S (name; version → `CanonicalVersion` or dropped when absent) |
| `origins` | S (per-surface origin map) | S (`origins`) | **D** (origin history flattened to last entry — D-3) |
| `resources` | S | S (`RuntimeResourceHandle` map) | **D** on `CanonicalScena` (survives only inside stage `config` payloads where referenced) |
| `providers` | S | **T** → `RuntimeProviderInstance` + `provider_config` (Row-12 canonicalisation applies) | **T** → plain `Mapping` in stage/config payloads (ValueIR typing lost — S8) |
| `memory` | S | **D** (S5 drop list) | **D** (both chains lose memory today) |
| `safety` | S | **T** → `safety_guards` + `safety_posture` (**D-10: posture hardcoded `"default"` at hydration.py:971**) | **T** → posture/config in stage payloads (no guard objects) |
| `ingress`, `allow`, `deny`, `registry` | S | **D** (S5 drop list) | **D** (not carried into CIR) |
| `run` (`RunChorusIR`) | S | **D** | **D** (chorus never executes on either chain — M.2.0 AF-3 note) |
| `stages` | **T** (governance/defaults applied; `block_presence` resolved) | **T** → `RuntimeStage{id, name, invocations, transitions, source_order, origin}` (drops stage governance/parallel/timeout/with-block fields) | **T** → `CanonicalStage{id, name, type, config, metadata, index, origin, inputs, outputs}` (type/config re-typed as plain mappings) |
| `entry_stage` | S | **S** (Chain A keeps entry stage) | **D** (`ExecutablePlan.entry_stage_id` is builder-defaulted, not authored-derived — AF-3 divergence) |
| `uses` | **T** (aliases → `NameVersionRef` resolution) | **D** beyond first-use (S5: uses-beyond-first dropped) | **D** (resolution consumed during bridge, not carried) |
| `artifact_graph` | S | **D** | **D** (zero-test-class flag, M.2.0 §5) |
| `metadata` (incl. governance metadata) | S + (g) tagged | **T** → `conflicts`/`inheritance_traces`/`hydration_logs` (injected stripped — K.5-Q3) | **T** → `CanonicalMetadata` (plain mappings; ValueIR provenance lost) |
| `governance_envelope` | S | **D** (S5) | **D** (not carried into CIR) |
| `concurrency_determinism`, `replay_metadata`, `seq`, `logical_tick`, `dsl_name`, `stage_order` | S/T (per S4 notes) | **D** | **D** |
| Transition `kind` (`goto`/`when`/`on_error`) | S (authored `TransitionIR.kind`) | **T** → `RuntimeTransition` (kind carried) | **T** → `CanonicalTransition.type` via R-C mapping (§5 below; D-1 repaired M.2.1) |
| Invocation arguments | S (ValueIR) | **T** → invocation dicts (primitives) | **T** → stage `config` payloads (primitives; **D-12: goldens never compare args**) |
| *(derived-additive per seam)* | governance envelope, defaults, (g) tags | `hydration_logs`, `ordering_index`, `safety_posture`, `parent_chain` | `schema_version`, `scena_id`, `index`, `inputs`/`outputs`, `trace`, `hash`, `errors` |

**Matrix reading.** The dominant loss seam is **S5** (Chain A hydration — widest drop
list, `round-trip-seams.md` §2) and **S8** (Chain B bridge — heaviest re-typing).
Neither chain preserves `memory`, `ingress`/`allow`/`deny`/`registry`, `run`,
`artifact_graph`, or `governance_envelope`; only Chain A preserves authored
`entry_stage`, provenance logs, and determinism hashing.

---

## 4. Artefact 2 — Chain-Join Equivalence Subset (Proposal)

AF-3: the chains never rejoin and are not contract-compared. This subset defines
**what a future join-comparator would be entitled to assert** — the minimal field
set where `RuntimeScena` (Chain A) and `ExecutablePlan` (Chain B) representations
of the SAME source scena must be join-equivalent.

### 4.1 In-subset (join-equivalence required)

| # | Surface | Equivalence predicate | Today's status |
|---|---|---|---|
| J1 | Scena identity (`name`, `version`) | exact | ✅ holds |
| J2 | Stage set (ids, names, kinds) | set equality (ids/name/kinds) | ✅ holds for single-scena sources; ⚠ duplicate names collapse (D-2) would break id-set equality |
| J3 | Stage config payload (invocation arguments, tool refs) | deep semantic equality after ValueIR→primitive reduction | ⚠ holds structurally; untested (D-12) |
| J4 | Transition graph structure (`from → to` edges) | edge-set equality | ✅ holds (post R-C) |
| J5 | Transition semantics (predicate per §5 mapping) | mapped-kind + condition equality | ✅ holds post R-C for all four kinds; D-1 repaired and pinned (M.2.1 §14.3) |
| J6 | Provider identities (name/version reachable per stage) | name/version equality | ⚠ holds for hub-bound providers; Row-12 string compatibility route may differ in shape (canonicalising to record form is the ratified direction) |
| J7 | Origins (last-writer per surface) | last-entry equality | ⚠ Chain B flattens history (D-3) — equivalence holds only at last-entry granularity |

### 4.2 Known-divergence register (excluded from join subset — explicitly NOT comparable)

| # | Divergence | Reason excluded |
|---|---|---|
| X1 | `entry_stage` | Chain A authored-derived; Chain B builder-defaulted (AF-3). Joining would false-fail |
| X2 | `memory` | Dropped on both chains — no comparable surface exists |
| X3 | Determinism hashes (7-hash envelope) | Computed over RuntimeScena surfaces only (S6); Chain B has no equivalent — every S5/S8 drop is invisible to replay verification |
| X4 | Provenance graphs (origins history, (g) tags, `hydration_logs`) | Chain B drops provenance entirely (plain mappings) |
| X5 | Multi-scena files | Chain B bridges only the FIRST scena (`chord_to_scena.py:236` — RS-U3) |
| X6 | Safety posture | Chain A hardcodes `"default"` (D-10); Chain B carries authored posture in payloads — not comparable until D-10 is ruled on |

### 4.3 Draft rule (for C-Q6 approval)

> A transition may not accept stronger authored semantics and emit weaker
> semantics without explicit justification (M-S9). Within the J1–J7 subset,
> chains must be join-equivalent; the X-register is the exhaustive list of
> permitted divergences, each requiring its own ruling. Any new field added to
> either chain's carriers must be classified into J (equivalent) or X
> (registered divergence) before the transition that introduces it is ratified.

**Enforcement status:** NONE. This rule is proposed for contract-test work only
after C-Q6 approval, and would be pinned per J-row (the D-12 gap makes today's
goldens insufficient).

---

## 5. Artefact 3 — Predicate Mapping Contract (Proposal)

Resolves D-11 (predicate vocabulary triple). Current surfaces:

- Authored: `TransitionIR.kind ∈ {goto, when, on_error}` (`chord/ir/types.py:681`)
- Canonical: `CanonicalTransition.type ∈ {goto, conditional, error, always, default}` (`chorais/scena/canonical.py:353`)
- Executable: `PredicateIR.kind ∈ {always, conditional, error, never}` (`chorais/runtime/executable_plan.py:21–27`)

### 5.1 Stage 1 — authored → canonical (R-C mapping table, ratified M.2.1 §14.3)

Implemented as `TRANSITION_KIND_TO_CANONICAL_TYPE`
(`chord/pipeline_v2/…/canonicalisation/passes/transition_normalisation.py`, exported):

| Authored `TransitionIR.kind` | Canonical `type` | Note |
|---|---|---|
| `goto` | `goto` | unconditional authored edge |
| `when` | `conditional` | condition expression carried |
| `on_error` | `error` | **D-1 repaired** (was degraded to `default`→`always`; AF-4/M-S9 reference case) |
| *(kind-less)* | `default` | synthesised kinds (e.g. `expansion_application.py:622`) retain canonical `"default"` — **never** re-typed to `"always"` |

> **Tech-lead ratification (2026-09-28, M.2 closure §3.1 — authoritative):**
> the kind-less row above is the ratified interpretation of the mapping
> contract: kind-less transitions canonicalise to `default` and are **never**
> re-typed to `always`. All future round-trip contract work carries this
> ruling. (Session log §14.15.)

### 5.2 Stage 2 — canonical → executable (`_normalise_predicate`, `executable_plan.py:130–147`)

| Canonical `type` | `PredicateIR.kind` | Carried data |
|---|---|---|
| `error` | `error` | — |
| `always` | `always` | — |
| `goto` | `always` | authored goto is an unconditional edge (R-C ratified comment in source) |
| `conditional` (or type-less **with** condition) | `conditional` | `expression` = stripped condition; `raw` = original condition text |
| `default` (type-less, no condition) | `always` | — |
| *(no canonical producer)* | `never` | `never` is a valid `PredicateIR.kind` with **no mapping input today** — reserved vocabulary |

### 5.3 Draft contract clauses (for C-Q6 approval)

> P1. The authored kind vocabulary is closed: `{goto, when, on_error}` plus the
> synthesised kind-less form. New authored kinds require a grammar-adjacent
> governance ruling (Batch M principle: language surface changes are governed).
>
> P2. Stage-1 mapping is total and lossless: every authored kind maps to exactly
> one canonical type; `on_error` maps to `error` (never `default`). Any unmapped
> kind must fail loudly (M-S9), not fall through.
>
> P3. Stage-2 mapping is total; `default`+condition composes to `conditional`
> (condition preserved verbatim in `raw`).
>
> P4. The composed pipeline goto→`always` and default→`always` converge on the
> same executable predicate. This convergence is **ratified semantics**
> (unconditional edge), not degradation: authored `goto` and synthesised default
> edges are semantically identical by design.
>
> P5. `never` is reserved vocabulary: no current producer emits it. Contract
> tests must not assert its production; a future producer requires a ruling.

**Enforcement status:** the R-C contract tests (M.2.1 §14.3) already pin stage-1
for all four kinds end-to-end (Chain B `on_error` restoration). The P1–P5 clauses
are the proposed formal contract; no additional enforcement exists or is proposed
without C-Q6 approval.

---

## 6. Artefact 4 — Unknown-Resolution Notes

Per the M.2.0 ratification overlay, RS-U2…RS-U4 feed this draft. Each unknown is
recorded with its draft position and what resolution the tech lead must supply.

### RS-U2 — duplicate-stage-name collapse (D-2)

- **Unknown:** whether any consumer relies on stage-name key collapse as intended behaviour.
- **Draft position:** the contract should REQUIRE stage-id uniqueness (J2 would
  otherwise be ill-defined). Name-keyed collapse is treated as a defect candidate,
  not ratified behaviour.
- **Resolution needed from tech lead:** ratify "unique stage ids required" as
  contract text, or identify a legitimate consumer of collapse.
- **Blocking:** J2 formalisation; any duplicate-stage contract test.

### RS-U3 — Chain B first-scena-only bridging (`chord_to_scena.py:236`)

- **Unknown:** whether the single-scena limitation is known/ratified.
- **Draft position:** the round-trip contract is defined **per scena**; a
  multi-scena file's Chain B bridge is out of the draft's scope and flagged as a
  registered limitation (X5). A multi-scena bridge is future work, not a silent
  extension.
- **Resolution needed from tech lead:** confirm per-scena scoping and whether
  multi-scena Chain B support enters a future tranche register.

### RS-U4 — `execution/` router surfaces vs chains A/B

- **Unknown:** seam behaviour of `sync_engine`, `event_router`, `error_router`
  (referenced in the chains but not forensically traced in M.2.0).
- **Draft position:** these surfaces sit **downstream of both chain carriers**
  (they consume `RuntimeScena`/`ExecutablePlan`-derived state). The draft treats
  them as seam-external: the contract binds carrier-level equivalence; router
  behaviour is governed by their own contracts. No join-subset row is claimed for
  them.
- **Resolution needed from tech lead:** confirm seam-external classification, or
  commission a forensic trace in a future phase before any contract row is added.

### Additional unknowns surfaced while drafting

| # | Unknown | Draft position |
|---|---|---|
| N1 | Whether `safety_posture="default"` hardcoding (D-10) has a ratification path | X6 divergence stands; repair requires a ruling (affects Chain A governance fidelity) |
| N2 | Whether `never` predicate kind has a planned producer | P5 reserved-vocabulary clause; no producer assumed |
| N3 | Whether origins history (pre-flattening) is required for replay determinism (Batch O concern) | X4 stands; flagged for Batch O input — flattening (D-3) may be determinism-relevant, not merely provenance loss |

---

## 7. Review Checklist for C-Q6 (Tech Lead)

1. Approve / amend the J-subset (J1–J7) and the X-register (X1–X6).
2. Approve / amend the §4.3 draft rule (J/X classification requirement for new carriers).
3. Approve / amend predicate clauses P1–P5 (§5.3).
4. Rule on RS-U2, RS-U3, RS-U4 resolutions (§6) — each gates specific contract-test work.
5. Rule on N1–N3 (§6) or defer with owners.
6. Confirm enforcement sequencing: which contract tests are authorised first
   (proposed: J-row pins for J1/J4/J5 — cheapest, already partially covered by
   R-C contract tests — then J2/J3, then X-register drift alarms).

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — C-Q6 review
**Scope:** HITL-3 Batch M — M.2.1 R-H draft package (non-binding)