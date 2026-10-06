# M.5.4.D — Candidate Structure (D-Tranche Preparation)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D (preparation only) |
| Basis | M.5.4.C ACCEPTED/CLOSED; rulings R-C1..R-C9 (session log §27.6); DP-C1..C5 accepted as implementation authority baseline (R-C9) |
| Status | GATES RULED 2026-10-02 (session log §28.4) — D-1..D-4 authorised, D-5 not authorised; D = Implementation and Infrastructure |

## 1. Purpose and Boundary

Per the M.5.4.C ratification, M.5.4.D is authorised to **prepare** only:

- implementation planning
- migration planning
- validation planning
- runtime integration planning
- tier implementation planning
- ownership resolution planning

This document proposes the D-tranche stage sequence, per-stage mutation and
validation scopes, rollback plans, and the decision gates that require
tech-lead rulings before implementation. It implements nothing.

**Fixed baselines (R-C9):** M.5.4.B evidence and M.5.4.C conclusions may not
be revisited without explicit contradiction or new evidence. The accepted
A-2 Full materialisation remains the execution baseline until validation
demonstrates otherwise (R-C4).

## 2. Ratified Baseline — Implementation Constraints

| Ruling | Implementation constraint |
|---|---|
| R-C1 | Ownership categories (Engine-Owned / LLM-Owned / Shared Contract / Declared-Only / Deferred) are the normative allocation rule for every D mutation |
| R-C2 | `transformation_rules` = **Desirable** (canonical classification); tier-composition impact assessed at D-4 review |
| R-C3 | Tier names: **Full / Balanced / Lean / Compressed**; *Minimum* retired; Compressed = constrained fallback for extreme context-pressure / smaller-context models, never the normal baseline |
| R-C4 | **Balanced** = first validation target when a corpus is authorised; Full remains execution default until then |
| R-C5 | `materialisation_tier` / `materialisation_version` / `materialisation_hash` (or equivalent) = **host-generated execution metadata**; host is the authority; required for replay, audit, differential analysis, regression investigation, forensics |
| R-C6 | Priority order **P3 → P1 → P2 → P4**; P5 deferred |
| R-C7 | No activation work for `authority_model`, `aggregation_modes`, `consensus_behaviour` (§16.25.2) |
| R-C8 | Inheritance flags = build-time graph semantics; no runtime inheritance assumed unless explicitly implemented and ruled |
| R-C9 | D determines HOW; C conclusions stand |

**Standing rulings still binding:** C-2/R-2 (conformance observational; no
deterministic output enforcement; deterministic infrastructure vs
probabilistic outputs explicitly separated), DP-2/§16.25.2 (arbiter/consensus
deferred), DP-5 (no transport/execution-authority redesign), DP-7 (no
grammar/EBNF/Chord changes; personas remain cognition specifications; routing
remains execution metadata), CR-08 (governed path must not be undercut),
D-7/D-8 (replay metadata and identity guarantees preserved), EBA-P (Host owns
authority; Boundary owns translation; Engine owns capability).

## 3. Proposed Stage Sequence (candidate)

| Stage | Ruling basis | Primary mutations | Gate status |
|---|---|---|---|
| D-1 | P3 (R-C6) | Materialiser io/metadata single-sourcing | **AUTHORISED** — must complete before any tier work (tech-lead sequencing ruling) |
| D-2 | P1 (R-C6) | `weights.dynamic_rules` engine composition | **AUTHORISED** — G-1 ruled: Option A, Engine-Composed |
| D-3 | P2 (R-C6) | Trigger-evaluation activation | **AUTHORISED** — G-2 ruled: conservative, fail-closed; corpus required before baseline |
| D-4 | P4 + R-C5 | Tier implementation + traceability metadata | **AUTHORISED** — G-3/G-4/G-5 ruled; after D-1 |
| D-5 | R-C4 (contingent) | Behavioural validation corpus | **NOT AUTHORISED** (G-6) |

Each stage follows the M.5 stage pattern: implementation report, validation
report, rollback verification, tranche review checkpoint. **No stage
self-authorises the next.**

### M.5.4.D-1 — Single-Source Metadata Consolidation (P3)

**Objective.** Resolve F-4/F-8: today `config.io_schema`,
`config.io_multiplicity`, `config.metadata_requirements`,
`config.required_output_fields` and `io_contract.input_fields` /
`output_fields` / `metadata_expectations` / `declared_multiplicity` carry
overlapping, recorded-disagreeing representations of the same contract
information into every prompt.

**Proposed design (for D-1 review).** One authoritative in-engine
representation (the io_contract object, already the conformance-driver
surface: id lexicalisation 0.981 on input/output fields) is parsed once from
Chord io_schema at materialisation time; all prompt carriage derives from
that single object. `config.*` duplicates become derived views or are
de-projected per tier. The exact canonical-source decision and the
information-equivalence proof are D-1 deliverables.

**Mutations:** materialiser prompt construction only. **Non-mutations:**
Chord grammar, io_schema semantics, persona definitions, registry, provider
contracts.

**Validation plan:** regenerate the 160-prompt corpus; prove information
equivalence (declared input/output/metadata field sets identical to
matrix-a2); determinism re-verification; prompt-diff review demonstrating
duplication removal without information loss; **no provider execution**.

**Risk / mitigation:** prompt bytes diverge from accepted A-2 → Evidence
Re-Baselining Appendix (M.5.3 Decision-1 precedent) records the retired
assumption; accepted corpora remain immutable historical baselines.

**Rollback:** revert materialiser changes; A-2 corpus untouched.

**Acceptance (candidate):** AC-D1-1 single-source proof (one parse, all
carriage derived); AC-D1-2 160/160 regenerated, information-equivalent;
AC-D1-3 100% determinism; AC-D1-4 no grammar/authority changes; AC-D1-5 no
provider execution; AC-D1-6 re-baselining appendix.

### M.5.4.D-2 — `weights.dynamic_rules` Ownership Resolution (P1)

**Objective.** Resolve the ownership of the largest zero-consumer surface
(≈304.1 chars ≈ 86 est. tokens ≈ 3.3% of every prompt; sole code reference is
a comment, `chord_adapter.py:57`) under the R-C1 model.

**Gate G-1 (composition-semantics ruling, ADR-grade per DP-C5-P1).** Options
paper with evidence, then ruling, then implementation:

| Option | Meaning | Evidence bearing |
|---|---|---|
| A — Engine-Owned | Evaluate declared rules in `_compose_weights` (rules already reference engine-computed context keys: `user_intent`, `cluster_type`, `risk_level`); effective weights gain rule contributions; realised state reflects them | Deterministic (R-2 favourable); rules are declared per persona; converts ≈3.3% prompt cost into engine-executed behaviour; concept vocabulary already reaches outputs (weights 1.000) |
| B — LLM-Owned declared-only | No composition change; surface remains model-interpreted; de-projection decided per tier (already excluded from Balanced/Lean/Compressed) | Zero-consumer status accepted as intentional; cost falls only via tiers |
| C — Shared Contract | Engine evaluates rules to produce realised annotations; prompt retains declaration | Highest carriage cost; dual carriage risk (F-8 pattern) |

Recommendation is a D-2 deliverable; the ruling is the tech lead's. Phase B
implements the ruled option only.

**Mutations (ruled option):** `cognition` weights composition path and/or
materialiser carriage. **Validation plan:** unit tests for composition
determinism (same inputs → same effective weights, repeatedly); realised-state
artefacts; corpus regeneration if carriage changes; no provider execution.

**Acceptance (candidate):** AC-D2-1 ruled option implemented exactly; AC-D2-2
composition determinism proven (if Option A/C); AC-D2-3 D-8 identity
untouched; AC-D2-4 no grammar changes; AC-D2-5 re-baselining appendix if
prompts change.

### M.5.4.D-3 — Trigger-Evaluation Activation Review (P2)

**Objective.** F-2 stands: `triggered_modes` = 0.0 across the accepted
corpus; declared trigger machinery is inert while behaviour modes themselves
are engine-executed and behaviourally visible.

**Gate G-2 (trigger-semantics ruling).** D-3 Phase A defines and rules:

- threshold types and their evaluation inputs
- `argument_received` semantics (what counts, who supplies it)
- evaluation timing (materialisation-time vs delegation-time)
- failure posture when a trigger references unknown context

Phase B implements engine evaluation producing `triggered_modes` as
engine-owned realised state **if and only if ruled**; prompt carriage
continues the A-2 declared-vs-effective representation (effective currently
always empty).

**Risk (recorded in DP-C5-P2):** activation may change persona behaviour
mid-programme. Mitigation: activation only under explicit ruling; behavioural
comparison deferred to the D-5 corpus gate; rollback = disable evaluation,
restoring the F-2 baseline.

**Acceptance (candidate):** AC-D3-1 semantics documented and ruled;
AC-D3-2 evaluation deterministic; AC-D3-3 realised-state carriage correct;
AC-D3-4 no grammar changes; AC-D3-5 loud failure on malformed triggers.

### M.5.4.D-4 — Tier Implementation + Materialisation Traceability (P4 + R-C5)

**Objective.** Implement the ratified tiers (Full / Balanced / Lean /
Compressed) in the materialiser and the R-C5 traceability metadata in host
execution metadata.

**Design gates:**

- **G-3 tier-selection authority.** Proposal: the **host** selects the
  materialisation tier as execution policy (EBA-P: execution policy is host
  authority) and passes it in the delegated execution context; the engine
  renders accordingly. Consistent with R-C5 (host-generated metadata; LLM not
  the authority). Requires ruling.
- **G-4 `materialisation_hash` scope.** Proposal: hash over the rendered
  prompt bytes (canonical materialisation identity), with tier and version as
  separate host-recorded fields; recorded in execution metadata and replay
  artefacts (D-7 carriage unchanged — replay ownership does not transfer).
  Requires ruling.
- **G-5 governance carriage in Compressed.** The ratified Compressed matrix
  drops `governance_boundaries` prompt carriage. CR-08 holds that the
  ungoverned-default path shall not become the operational execution path.
  Decision required: (a) retain `governance_boundaries` carriage in every
  execution-eligible tier, or (b) restrict Compressed to contexts where
  governance is enforced entirely host-side (prompt carriage not the
  enforcement surface). Evidence: `governance_boundaries` is retained in
  other tiers on safety-declaration grounds, not behavioural evidence; zero
  engine consumers today. **This gate is the candidate structure's principal
  flag — see §6.**
- Tier-composition review: final per-tier surface sets confirmed at D-4
  review, including the R-C2 `transformation_rules` Desirable reclassification
  (currently Balanced ✔ / Lean ✖ / Compressed ✖).

**Mutations:** materialiser (tier composition, selection plumbing), host
execution-metadata recording (R-C5 fields). **Non-mutations:** provider
runtime, transport, routing, retries (DP-5); grammar (DP-7); replay ownership
(D-7).

**Validation plan:** per-tier corpus regeneration (4 tiers × 16 personas ×
10 questions = 640 prompt artefacts); determinism per pair; Full-tier
byte-comparison against the post-D-1 baseline (D-1 sequencing means Full
diverges from accepted A-2 — handled by the re-baselining appendix, not by
silence); metadata recording verified in replay/execution artefacts; **no
provider execution**.

**Default:** Full remains execution default (R-C4). Compressed implemented
as fallback, never default.

**Acceptance (candidate):** AC-D4-1 four tiers implemented per ratified
matrices as amended at review; AC-D4-2 640/640 artefacts, 100% determinism;
AC-D4-3 R-C5 metadata present, host-generated, replay-carried; AC-D4-4
execution default remains Full; AC-D4-5 no provider execution; AC-D4-6 no
ownership drift (EBA-P review).

### M.5.4.D-5 — Behavioural Validation Corpus (contingent; separate authorisation)

Executed **only if separately authorised** (R-C4 makes Balanced validation
conditional on a future corpus; the M.5.4.B closure deferred corpus generation
to future authority — that deferral is not lifted by D).

- M.5.4.B methodology: full corpus through the delegated provider path;
  prompt byte-equality and determinism evidence; conformance, differentiation
  (F-B-3 check), truncation accounting; comparison against the accepted B
  corpus.
- Balanced is the first target (R-C4). Tier A/B comparison (Full vs Balanced)
  is the minimum scope; further tiers only if ruled.
- Provider execution only; OLLAMA per standing configuration; machine
  readiness confirmed with the operator before runs (M.5.3 precedent).

## 4. Sequencing and Baseline Management

```mermaid
graph TD
    A[D-1 Metadata consolidation] --> B[D-2 dynamic_rules ownership G-1]
    B --> C[D-3 Trigger activation G-2]
    C --> D[D-4 Tiers + traceability G-3 G-4 G-5]
    D --> E[D-5 Validation corpus G-6 contingent]
    E -.-> F[M.5.4.E or closure review]
```

- Strict sequence per R-C6; shared materialiser write-scope forbids
  parallel stages.
- Baseline evolution: accepted A-2 → post-D-1 corpus → post-D-4 per-tier
  corpora. Every prompt-diverging stage ships an Evidence Re-Baselining
  Appendix; accepted historical corpora are never overwritten.

## 5. EBA-P Compliance Plan

| Boundary | D-tranche position |
|---|---|
| Host owns authority | Tier selection (G-3), traceability metadata authority (R-C5), replay ownership (D-7 unchanged), governance enforcement (CR-08) |
| Boundary owns translation | No grammar/EBNF/contract changes (DP-7); delegated contract shape unchanged (C-1 ruling direction preserved) |
| Engine owns capability | Materialisation rendering, weights composition (per G-1), trigger evaluation (per G-2) |

Every stage report re-runs the mandatory EBA-P and registry reviews; any
detected drift halts the stage.

## 6. Decision Gates — RULED (2026-10-02, session log §28.4)

| # | Ruling |
|---|---|
| G-1 | **Option A — Engine-Composed.** `dynamic_rules` promoted toward Engine-Owned; engine evaluates declared rules during weight composition (rules are execution directives, not reasoning prose) |
| G-2 | **Proceed, conservatively.** Timing: Admission → Context analysis → Trigger evaluation → Weight composition → Materialisation. Thresholds: numeric `threshold >= value`; boolean true/false; Any = presence only. Malformed triggers **fail closed**. Trigger activation is behaviour-changing — validation corpus required before baseline |
| G-3 | **Host selects, engine renders, LLM consumes.** The LLM never selects a tier — it is not authoritative for execution configuration |
| G-4 | **`materialisation_hash` = rendered prompt bytes only.** Tier/version/hash recorded separately. Deterministic replay becomes trivial |
| G-5 | **Governance retained in all execution-eligible tiers** — Compressed carries `governance_boundaries` in compressed form: governance-compressed, not governance-removed |
| G-6 | **Validation corpus NOT authorised.** D-1..D-4 authorised; corpus design follows implementation completion |

**Additional ruling:** D-1 must complete before any tier implementation work
(tiering before deduplication would compress duplicate data instead of
removing it). **Characterisation:** D = Implementation and Infrastructure,
not behavioural optimisation.

## 7. What This Preparation Did Not Do

No code, prompt, persona, io_schema, grammar, registry, or provider mutations.
No provider execution. No corpus generation. Mutations limited to ratification
addenda on accepted C artefacts (R-C2/R-C3), this document, and session-log
entries — inventoried in session log §28.2.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration