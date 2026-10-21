# ADR Preparation Material — Pipeline Canonicalisation & Convergence Strategy

**Status of this artefact:** PREPARATION MATERIAL — **DRAFT — NOT RATIFIED.** Not an ADR. Held in the ECOS-A tranche record directory pending authority review, number assignment, and approval for submission to `docs/adr/` (protected area; approval-gated per ADR-0094 precedent). No existing ADR is modified by this artefact.

**Prepared by:** WU-3C, ECOS-A, 2026-10-15 · **Design basis:** `WU3C-PIPELINE-CONVERGENCE-STRATEGY.md` (same directory; §3 assimilation matrix, §8 blast radius, §9 retirement inventory, §10 roadmap)
**Evidence basis:** `WU1-SEMANTIC-MODEL-SURVEY.md` (40-fork register) · `WU3A-PIPELINE-AUTHORITY-ASSESSMENT.md` (parity, fidelity, classification, option analysis) · `WU3B-CANONICALITY-RECONCILIATION-ASSESSMENT.md` (canonicality history C1–C5, checkpoint questions Q1–Q7) · `WU3-ADR-0078-RATIFICATION-PACKAGE.md` (lossless type model, conditions C1–C5) · WU-3C session investigation (v2 inventory decomposition, sutarti-coupling sweep, wiring erratum)
**Authority rulings consumed:** G1–G6 (session-log §6) · W-1…W-4 (implementation hold EXTENDED; this artefact is governance material — non-implementing) · ECOS programme rulings (unify first, extend second; RegistryHub singular entrypoint; discovery = ECOS, distributed validation = HITL-4)

---

## Provisional title / filename

`ADR-XXXX-pipeline-canonicalisation-and-convergence.md` *(provisional number ADR-XXXX; assign at submission against the `docs/adr/` sequence)*

## Status line for the submitted ADR

```text
Status: DRAFT → (authority gate) → PROPOSED → ACCEPTED
Potentially supersedes: ADR-0074 (system-wide execution-spine reading only — see disposition map)
Potentially amends: ADR-0078 (ratification conditions C1–C5, WU-3 §11), X.11 Runtime Wiring Blueprint (approval-gated correction item per G1)
Remaining authoritative: ADR-0094 (unified stage & action semantic contract), chord/ir/types.py + AF-1/AF-7
                        (semantic-model authority per G2), ADR-0075 (lane-scoped, unchanged)
```

---

## DRAFT ADR TEXT (verbatim submission candidate)

### Context

Chorais execution semantics are forked across surfaces. The ECOS-A WU-1 survey registered **40 semantic forks** across stage, action, tool-invocation, orchestration, and cross-cutting concerns, including a documented authority conflict between ADR-0074 and the X.11 Runtime Wiring Blueprint over the v1/v2 execution spine (fork S2). Per-surface forks make the execution surfaces un-consumable by a single contract: lowering and runtime cannot both consume one semantic model while each surface re-derives its own.

The fork's history is now established by evidence:

- **Execution reality (WU-3A).** The executed spine is v1 end-to-end: `run_chord_source` (`chord/bootstrap/run_chord.py:583–593`) called by `chord_runner.py:242–252`, `debug_cli.py:250–259`, `chord_executor.py:199–203`, `runtime_adapter.py:28–31`, and all executed-path golden suites. `pipeline_v2` was born compiler-only (B2.4, commit `bf7d4ffa`, 2026-05-31); `runtime_v2` was born spec-complete (`053f10e1`, 2026-05-31). Neither ever gained a production execution consumer. The v2 compile input boundary is empirically broken (`compile_scena_ir_v2` raises `AttributeError` on canonical scena at `lowering.py:104`), and the v2 type layer is materially lossy (StageIR 28→6 fields = 21.4% retention; InvocationIR 7→4 = 57.1%; TransitionIR 5→4 = 80% with the predicate field dropped; ScenaIR 29→19 = 65.5%; digests computed post-erasure).
- **Canonicality history (WU-3B).** Canonicality was granted exactly once — **lane-scoped** (Path B lane B1) and status-limited (`Proposed`, ADR-0074, 2026-05-31). It was **never activated**: no cutover tranche, no wiring change, no X.11 amendment, no v2 freeze surfaces exist. It was **never singularly superseded**: three senses of "canonical" (lane design baseline; semantic-model authority AF-1/AF-7; execution-contract anchor per G1 + ADR-0094) acted by different authorities without reconciliation. Integration was **designed → implemented (modules) → named as future work → never scheduled → never executed**. The S2 contradiction is explained by chronology, not by any authority act: X.11 (2026-05-30, executed-path, v1) predates ADR-0074 (2026-05-31, lane-scoped `Proposed`) by one day; the conflict exists only when 0074 is read system-wide — a reading no record made official. ADR-0074 remains `Proposed` 4+ months on while now being load-bearing twice (G1 anchor; ADR-0094 spine), and ADR-0072–0089 are absent from the `docs/adr/README.md` index.
- **Fork composition (WU-3C).** The v2 fork (5,358 LOC) decomposes into two materially different halves: a **local execution spine** (`runtime_loop_v2` + seven local modules, ≈ 1,715–1,815 LOC, zero distributed tokens in the seven local modules) and **distributed-shaped surfaces** (`distributed_hooks_v2` 785 LOC at 100% distributed-domain; `sealing_v2` distributed machinery ≈ 312 LOC; combined ≈ 38–41% of the runtime-v2 family). `chord/pipeline_v2` (2,443 LOC) carries only a compiler-side metadata-lineage axis (65 distributed token sites ≈ 2.7%) — no mesh execution semantics. **There is zero sutarti coupling in either direction**: no `*_v2` module imports `sutarti/`, and sutarti (178 files, 25,632 LOC) imports the v1 stack only. The distributed shape of v2-named files is **CEIT-2.7.x distributed-substrate lineage**, not evidence of v2 execution adoption. An erratum against WU-3A §9.2/F9 is recorded: `distributed_hooks_v2` is not wired into the executed stack; its only in-package consumers are the dormant `runtime_loop_v2` and the package export surface, while the CLI-consumed v2-named module is `drift_detection_framework` (`chorais/chorais/cli/runtime_cli.py:47–51`, an operator surface). `SealingEngineV2`'s distributed machinery is consumed cross-tier by the dark/golden/integration x27 distributed suites. `assembly_lowering` is the only pipeline_v2 component with production soak (Batch M persona materialisation).

The repository therefore reflects **unfinished convergence, not a completed migration**: multiple artefacts claim authority, the declared-canonical v2 stack never executed, and the executed v1 stack was never declared canonical.

### Decision

*(Proposed target state — submitted for authority approval. Performs no authority act.)*

Adopt **assimilation over replacement** as the convergence posture: ECOS converges the v2 fork into the authoritative execution path by **absorbing concepts** — not by promoting v2 code, porting v2 types, or swapping the executed spine.

1. **Single semantic authority.** The canonical Stage & Action semantic model is `chord/ir/types.py`, bound through the Unified Stage & Action Semantic Contract (ADR-0094, filed 2026-10-15) and the G-series rulings. No v2 type is canonical; `pipeline_v2` remains non-authoritative until ADR-0078 ratifies the lossless model (G2).
2. **Single lowering authority.** The executed lowering chain (chord IR → `chord_to_scena` → CanonicalScena → v1 execution surfaces) is authoritative. The pipeline_v2 pass structure (lower → project → enforce semantics → emit handoff envelopes) is assimilated as a **post-canonical refinement pass** re-expressible inside the authoritative path — proposed only **after** ADR-0078 ratification, and only over the lossless type model.
3. **Single execution authority.** The executed v1 spine remains the execution authority throughout convergence. The v2 loop spine is **not assimilated as a spine replacement** (zero production soak, untyped `Mapping` loop contract, duplicates the live spine): contract-level unification via the ADR-0074/ADR-0094 anchors (`RuntimeStage` / `RuntimeTransition` / `RuntimeScena`, per G1) achieves the mandate without a spine swap. ADR-0074's system-wide execution-spine reading is dispositioned through the supersession gate (disposition map below).
4. **One authority chain.** ADR-0094 (semantic contract) → ADR-0078 (lossless type model, conditioned) → convergence implementation. Where an ADR and an architecture blueprint disagree, the ADR wins (G1 principle); blueprint corrections proceed through their own approval gates.

### Convergence Rules

**What survives (retained as-is):**

- `assembly_lowering` — the only pipeline_v2 component with production soak (Batch M persona materialisation); retained in every convergence path.
- The executed v1 execution spine and its golden-tested behaviour.
- The distributed-shaped v2 surfaces — `distributed_hooks_v2` (entire) and `sealing_v2:153–467` — retained as CEIT-2.7.x substrate lineage, HITL-4-facing under recorded ECOS ownership (programme Q5/Q7), x27-consumed; **out of ECOS-A convergence scope** and not retirement-eligible in this tranche.
- `chord/ir/types.py` — untouched; remains the semantic authority (G2).

**What is assimilated (concepts into the contract and executed path; conditions per strategy §3):**

1. Digest-chained state transitions — over L1-authoritative forms, with the transition vector carrying **predicate + priority** (WU-3 §7).
2. Deterministic recovery priority ladder (FAIL_STOP → DETERMINISTIC_FALLBACK_ROUTE → DETERMINISTIC_RETRY → COMPENSATING_ACTIONS_ONLY → FAIL_STOP) as recovery vocabulary, aligned with v1 recovery machinery.
3. Micro-batch planner layering with per-plan-entry attestation (concept; payloads typed under the lossless model).
4. Batch-ordered deterministic execution with stable merge ordering `(route_key, sequence_index, invocation_id)` and canonical output normalisation.
5. The canonical error-family registry from `chord/pipeline_v2/errors.py` (`ERROR_CODE_FAMILY`, envelope factories); `E-DIST` classification retained as a recoverability class only — provider invocation remains out-of-band binding material, never an invocation kind (G3).
6. Dataclass-aware `canonical_json` / `canonical_digest` helpers — deduplicated into one helper family.
7. Local envelope-sealing concept (result/replay/debug envelopes, `final_state_hash`), mapped onto the ADR-0094 snapshot model.
8. RoutePlan immutable freeze + signature — one RoutePlan vocabulary (WU-1 S-series).
9. The semantic-enforcement diagnostic metadata shape (surface/path/severity/family) — not the enforcement of v2 vocabularies.
10. Failure-path routing concepts from `routing_v2` degraded routes, as vocabulary.

**What is retired (retirement-eligible **after** convergence; per-item authority disposition under G6; none enacted before):**

- `chord/pipeline_v2/scena_merge.py` (empty file, no consumers).
- `deterministic_error_vector` in `chord/pipeline_v2/ordering.py` (dead code).
- `_fallback_*` uncalled surfaces (orphaned D-6 masking scaffolding).
- Per-module duplicated canonical-JSON/digest helper copies.
- v2 shadow types (`ScenaIRv2` / `StageIRv2` / `InvocationIRv2` / `TransitionIRv2` / `MetadataV2` and kin) — only after ADR-0078 ratification and lowering convergence.
- The v2 loop spine as code (`runtime_loop_v2` + local modules) under the contract-first path — after concept port and suite disposition (b12/b13); the spine is **not assimilated** as the execution spine.

**What remains under review (contract-design decisions, not resolved here):**

- Carriage of the `DistributedLineageV2` six-key metadata axis in the unified contract — a deliberate decision on the HITL-4 ownership boundary; its **fabricated defaults** (`lowering.py:178–187`) must not survive into any canonical form.
- CLI `debug_plan` decorative v2 compile display — retire or re-home post-repair.
- Broken debugger-envelope compile path (`lowering.py:104`) — repair or retire post-ADR-0078, sequenced with M.2.1 D-6 fail-closed discipline.
- `ExecutionPlan` collisions, `ExpandedScena` duplication, dead authority surfaces — catalogued in contract material; disposition by authority (G6).

### Non-Goals

1. **No semantic erosion.** Convergence must not lose semantic information relative to the ADR-0094 canonical contract. The WU-3A §8 / WU-3 §3.7 losses (field-dropping, type-erasure, vocabulary misalignment, predicate-free transition digests, fabricated metadata defaults) are standing defects — never adopted as convergence cost.
2. **No behavioural regression.** Executed-path behaviour is preserved at every stage; behaviour-bearing changes are confined to hold-gated stages behind existing interfaces.
3. **No test-regression acceptance.** The suite stays green at every landing; failures are raised and surfaced immediately (ECOS-A mandate clause); impact-bearing stages carry their own evidence before execution.
4. **No authority activation.** This ADR performs no authority act: it activates no canonicality, ratifies nothing, retires nothing, lifts no hold, and modifies no existing ADR. ADR-0074/ADR-0078 are not ratified by this text.
5. **No v2 promotion by default.** Nothing herein promotes `pipeline_v2` or `runtime_v2` to canonical by default; re-expression as a lower layer is proposed only after ADR-0078 ratification.

**Explicitly out of scope:** grammar items (G4); sutarti internals — external semantics converge at `sutarti_bridge`, one external contract, multiple internal implementations (G5); disposition of x27-consumed distributed surfaces (substrate/HITL-4 coordination); X.11 blueprint correction (separate approval gate); implementation work while the W-3 hold stands.

### Success Measures

1. **Authority ambiguity removed** — one recorded authority chain for semantic model, lowering, and execution; the S2 contradiction dispositioned through the record set.
2. **Duplicated infrastructure reduced** — duplicated planners, digest helpers, shadow types, and dead surfaces retired or merged per the disposition map (G6 catalogue).
3. **Semantic fidelity preserved** — no semantic loss relative to the ADR-0094 contract; typed-payload adoption only under the ADR-0078 lossless model, evidenced by the field-preservation matrix.
4. **Test fidelity preserved** — suite green at every landing; x27 distributed tier untouched within ECOS-A scope; x140 export-surface verification on any export change.
5. **Execution behaviour preserved** — executed-path goldens unchanged throughout convergence.

### Alternatives considered

- **Promote v2 / repair-and-integrate** (WU-3A Option A; WU-3B Q6 path 1): rejected by evidence — lossy types, broken input boundary, zero production soak; reversing recorded positions (G2, unify-first-extend-second) without necessity.
- **Retire v2 outright** (WU-3A Option B; WU-3B Q6 path 2): rejected — discards ten assimilable concepts and the substrate lineage retained by CEIT-2.7.x and consumed by the x27 cross-tier suites; distributed-surface retirement is out of ECOS-A scope.
- **Continue parallel operation** (WU-3A Option D; WU-3B Q6 path 4): rejected — leaves the S2 authority conflict permanently open and duplicates infrastructure indefinitely, contrary to the ECOS-A mandate.
- **Wholesale authority reset** (WU-3B Q6 path 6): not adopted as such — the supersession/amendment map routes ADR-0074 status, ADR-0078 conditions, and X.11 correction through their own recorded gates rather than a blanket reset.
- **Partial convergence only** (WU-3B Q6 path 5): subsumed — the Minimal-first staging (strategy §8.4/§10) is this decision executed in stages, not a separate alternative.

### ADR disposition map

*(Identifies relationships; modifies no existing ADR.)*

- **Potentially superseded:** ADR-0074 — in its **system-wide execution-spine reading only**. The lane-scoped grant (WU-3B F1) and ADR-0074's authority-precedent role (G1: the ADR wins over the blueprint) remain recorded. Its status disposition (`Proposed`, load-bearing) is an open authority act (WU-3B F6/F8).
- **Potentially amended:** ADR-0078 — the ratification conditions C1–C5 (WU-3 §11: lossless typed-carrier model, vocabulary convergence, merge reliance with evidence preservation, L1-provenance digests with predicate+priority, G4 exclusions) bind every type-shaped rule of this ADR. X.11 Runtime Wiring Blueprint — candidate correction item remains its own approval-gated follow-on (G1).
- **Remaining authoritative:** ADR-0094 (unified stage & action semantic contract, filed 2026-10-15); `chord/ir/types.py` + AF-1/AF-7 semantic-model authority (G2); ADR-0075 (lane-scoped error propagation & recovery — extended, not weakened, by the assimilated ladder vocabulary); the recorded ECOS programme strategy (unify first, extend second; RegistryHub singular entrypoint).

### Conformance (how compliance is evidenced)

1. Single-vocabulary conformance assertions (kinds, predicates, ordering keys, hash inputs) per the ADR-0094 conformance model, on the reference corpus and golden fixtures.
2. No-erosion evidence: the WU-3 field-preservation matrix applied to any typed-payload adoption; digests computed over L1-provenance forms only.
3. Suite green at every landing; x27 distributed tier untouched within ECOS-A scope; x140 verification on any export change.
4. xm8 pins and the HITL-3 five-fixture sentinel unchanged; any touch is a separate authority event.
5. No retirement enacted without per-item authority disposition (G6).

### Open questions (for the accepting authority)

1. Convergence-direction confirmation: whether ECOS-A adopts assimilation-based convergence via this draft (strategy §14 item 1), versus the WU-3B Q6 option-space alternatives.
2. Scope ruling on the distributed-shaped v2 surfaces: formal out-of-ECOS-A-scope declaration with disposition deferred to substrate/HITL-4 coordination (strategy §14 item 2).
3. Sequencing relative to the open checkpoints: WU-3 disposition (Posture A/B), the W-3 hold Lift/Extend decision, and ADR-0078 review — this ADR's type-shaped rules are conditioned on ADR-0078.
4. Number assignment and confirmation of the supersede/amend map at submission (approval-gated, per ADR-0094 precedent).

---

## Submission checklist (for the approval gate)

- [ ] Authority review of this draft together with `WU3C-PIPELINE-CONVERGENCE-STRATEGY.md`
- [ ] Provisional number confirmed against the `docs/adr/` sequence
- [ ] `docs/adr/` write performed only after explicit approval (protected area)
- [ ] ADR-0074 status disposition tracked as its own authority act (potentially superseded — system-wide reading)
- [ ] X.11 blueprint correction item tracked separately (approval-gated; G1)
- [ ] ADR-0078 ratification package disposition tracked (conditions C1–C5 gate this ADR's type-shaped rules)
- [ ] Erratum acknowledgement (WU-3A §9.2/F9 wiring correction, strategy §6.7/F5) recorded in the tranche record

*End of ADR preparation material. Draft only — ratification occurs solely through the recorded authority gate. No existing ADR was modified by this artefact. Citations current at HEAD `0d20ecba`.*