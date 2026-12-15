# WS4-D3-JOIN-SEMANTICS-CONTRACT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D3)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§3 strategy-first; §4 ANY/QUORUM; §5 QUORUM evidence; §14 zero-language-change)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D2-PARALLEL-EXECUTION-DESIGN-01, WS4-D12-STRATEGY-CAPABILITY-MATRIX-01 (parse-probe evidence), WS4-PRIMITIVE-INVENTORY-01, concurrency fixture corpus, `strategy-samples/`.
**Status:** COMPLETE — contract recommendation for Authority review; binding on implementation only upon Authority issue.
**Carried concerns visible:** RC-I11-1 (OPEN, ECOS-J), RC-P4-1 (OPEN, ECOS-J). Unaffected by this contract.

---

## 1. Purpose

D3 formalises the completion, aggregation, failure and determinism semantics of the WS-4 coordination model defined in D2. Every semantics below is expressed **using existing authored language** (`> parallel`, `> parallel { … }`, `> parallel strategy <name>`, `> wait`, `> aggregate`, `> deterministic`, `timeout <dur> <mode>`) — zero grammar, parser, AST or EffectiveIR change (Determination §14).

## 2. Participant model and identity

A **participant** is one unit of concurrent work inside a coordination scope (D2 §5.2):

| Level | Participant | Identity (deterministic key) | Authored by |
|---|---|---|---|
| **Level-S** | a deferred `> parallel` stage | `stage:<name>` | `stage X > parallel { … }` (or `> parallel` marker + body) |
| **Level-I** | one invocation of a `> parallel { … }` block | `tool:<target>#<invocation_index>` (index = authored source order, pre-assigned by the coordinator) | invocations inside a stage's parallel block |

A **coordination scope** is one join event: for Level-I, the parallel-block stage; for Level-S, the set of deferred `> parallel` stages flushed at a join stage.

Participant status vocabulary (closed): `pending → running → succeeded | failed | timeout | refused | abandoned`.
- `refused` — governance refusal; the participant's subprocess **never started** (SP-08 posture under concurrency; P4-11).
- `timeout` — participant or scope deadline expired under mode `continue`.
- `abandoned` — post-join straggler under deferred cancellation (§4); excluded from aggregation, outcome recorded as post-join evidence.

## 3. Strategy vocabulary (closed, fail-closed)

The grammar accepts any identifier after `strategy` (`STRATEGY IDENTIFIER`, `Chord.g4:486–489` — D12 §2 open-vocabulary finding). This contract closes the vocabulary at admission: **recognised names receive semantics; every other name fails loudly at materialisation** (`scena.materialisation.unknown_parallel_strategy`, naming stage and authored name). No silent default, no silent ignore (EBC-1).

| Strategy (authored) | Runtime-normalised | Completion condition | On participant failure | Result selection |
|---|---|---|---|---|
| `ALL` | `all` | Every participant reaches terminal status | Stage **fails** at join completion; all failures attributable | All participant results, merged in authored source order |
| `first` | `first` | **First participant to reach terminal status** (success or failure) completes the join | The completing participant's own terminal status decides the stage outcome | That participant's result (or failure); winner recorded explicitly |
| `any` | `any` | **First participant to succeed** | Participant failure does **not** complete the join; join continues | First success; winner recorded explicitly. All participants failed → stage fails with the aggregated participant failures (explicit, no fallback execution) |
| `named` | `named` | **Every required participant succeeds** (required set = §6) | Stage fails when a required participant fails | Results of required participants (and any non-required successes, per §8 merge) |
| `quorum_<n>` | `quorum(n)` | **n participants succeed** | Join continues while ≥1 participant can still succeed; when remaining-possible successes < n, stage fails `runtime.join.quorum_unattainable` | All successful participants' results (set-valued), merged in authored source order; n recorded in evidence |

Default when `> parallel` is authored **without** a strategy: **`all`** (derived default; Commission D11 "Present/Derived"; P4-03's "complete after A, B and C finish" is the default posture, not new syntax).

### 3.1 Case handling for `all` (Authority decision input AI-1)

Empirical asymmetry (D12 §2): lowercase `all` **cannot** be authored (reserved lexer token `ALL : 'all'`, `Chord.g4:1150`); uppercase `ALL` parses. Recommended contract: the runtime **normalises case-insensitively** (`"ALL"`, `"All"`, `"all"` → `all` — moot for lowercase since unauthorable, but the normalisation makes the vocabulary total over the identifier space and future-proof), and the **documented authoring form is uppercase `strategy ALL`**. The lowercase form is recorded as unauthorable-by-lexer (authoring asymmetry, not a functional gap; no grammar change requested).

### 3.2 QUORUM value carriage (Determination §5 resolved)

The value n is carried by the **convention-encoded identifier** (`strategy quorum_2` — parses, survives AST and EffectiveIR as `parallel_strategy = "quorum_2"`, probe-proven). The runtime parses the `_`-separated numeric suffix. Malformed forms fail loudly at admission:

| Authored | Admission result |
|---|---|
| `quorum_2` … `quorum_<n>`, n ≥ 1 | Admitted; n parsed |
| `quorum` (bare) | **Loud** `scena.materialisation.malformed_parallel_strategy` (no N carrier) |
| `quorum_0`, `quorum_<n>` with n < 1 | **Loud** (non-positive quorum) |
| `quorum_<non-numeric>` | **Loud** (malformed quorum suffix) |
| `QUORUM(2)` | **Cannot be authored** (grammar has no strategy-argument production — D12 §3); parenthesised form available only via a future WS4-PC-6 Authority decision input; **not requested** |

**Impossible quorum (P4-09):** n is validated against the statically known participant count at admission (Level-I: block invocation count; Level-S: the `wait_for` set). n > participant count → **loud at materialisation** (`scena.materialisation.impossible_quorum`, naming stage, n, participant count). No runtime surprise is possible.

## 4. Cancellation policy (Commission §6 / D5 — the minimum coherent model)

All strategies that complete before all participants finish (`first`, `any`, `named` for non-required participants, `quorum_<n>` after the n-th success, and timeout modes) apply the **deferred cancellation with bounded drain** posture (D2 §7):

1. The join **decides** at the strategy completion point; remaining participants are excluded from aggregation from that instant.
2. Participants continue to natural completion (threads/subprocesses cannot be forcibly terminated); the coordinator performs a **bounded drain** (capped by outstanding participant deadlines) to record their terminal outcomes as post-join evidence, status `abandoned`, never aggregated, never decision-bearing.
3. Forced termination is out of scope (would require supervision inside excluded provider surfaces). Recorded as a standing limitation; hard cancellation requires a future Authority act.

This is the recommended smallest coherent cancellation model: it uses only the three authored timeout modes, adds no cancellation syntax, and produces complete evidence for the losers — which is what P4-04/P4-05 actually require to be *proven*.

## 5. Failure classification and propagation (P4-08)

Participant failure types and their canonical attribution:

| Participant terminal status | Cause | Canonical evidence |
|---|---|---|
| `failed` | Tool/provider error or explicit failure result | Existing canonical error chain (unchanged WS-1 failure typing) + participant key |
| `refused` | Governance refusal (prohibited operation, unadmitted, unknown capability) | Refusal error unchanged from the sequential path; subprocess-start count for that participant = 0 |
| `timeout` | Deadline expired under `continue` | `runtime.join.participant_timeout` with deadline, mode, participant key |
| `abandoned` | Post-join straggler | Post-join evidence record; excluded from aggregation |

Stage failure aggregation: under `all`, all participant failures are aggregated (none hidden); under `any`/`first`, the completing failure is primary and the rest recorded as concurrent failures; under `named`, required-participant failures are primary. Error precedence matches the existing `on_error` transition semantics (unchanged).

## 6. Join composition rules (Level-S and Level-I)

| Authored shape | Semantics |
|---|---|
| Stage with `> parallel { … }` block + strategy | **Level-I scope**: block invocations are the participants; the strategy governs the stage's completion; stage result per §3/§8 |
| Stage(s) `> parallel` (marker) + join stage with `> wait A, B, C` | **Level-S scope**: the parallel stages are participants; the join stage waits for the `wait_for` set; the join stage's strategy (default `all`) governs completion |
| Join stage with `> wait …` + `> aggregate` | Wait semantics + result merge (§8); the join stage's own invocations execute after the join decision |
| Join stage `> aggregate` without `> wait` | Joins **all** participants currently deferred at that flow point (the complete deferral set flushes — D2 §11); default `all` strategy |
| `> parallel` stage + `> wait` on the **same** stage | **Loud ambiguity failure** at admission (`scena.materialisation.ambiguous_join_composition`): one stage cannot be both fan-out participant and join point in WS-4 v1. Recorded as a v1 restriction, not a language judgment |
| `> wait` names that do not resolve to stages | Existing linkage behaviour (pinned builder) — unchanged; no re-targeting of wait names at invocation identities |

**NAMED required set:** the `wait_for` list, exactly as authored (P4-05: `stage J > wait B` completes only after B succeeds, while non-required participants A and C follow deferred cancellation). Missing/unresolvable names fail via existing linkage; a required name resolving to a stage that is not a deferred parallel participant is a loud admission failure (`scena.materialisation.wait_target_not_parallel`).

**Level-I NAMED — DEFERRED-EXPLICIT:** invocation participants cannot be named (`wait_for` resolves against stages; renaming the resolution surface would require a pinned `chord/ir/builder.py` change). Level-I named-join is recorded as deferred with this rationale; Commission P4-05 is satisfied at Level-S, which is the language's authored join surface.

## 7. Timeout semantics (formal; P4-07)

Authored `timeout <duration> <mode>` (modes `continue | partial | freeze`, grammar-proven; `StageIR.timeout_ms`/`timeout_mode`) becomes consumed for the first time:

| Mode | Deadline level | On expiry |
|---|---|---|
| `continue` | **Participant** deadline (each participant bounded by the authored duration from its dispatch) | Timed-out participant → status `timeout`; join continues per strategy. Under default `all`: stage fails at join completion with timeout-attributed participant failures |
| `partial` | **Scope** deadline (whole join bounded) | Join completes immediately with the successful subset aggregated (stage records partial completion `runtime.join.timeout_partial`); unfinished participants → `abandoned` per §4 |
| `freeze` | **Scope** deadline (whole join bounded) | Join stops waiting and the **stage fails loudly** (`runtime.join.timeout_freeze`); unfinished participants continue to natural completion, excluded from aggregation, recorded as post-join evidence |

Reconciliation with host limits: the authored scope deadline is min-ed with the host `execution_limits.timeout_ms`; authoring can never loosen the host limit (D2 §7). Timeout evidence records mode, deadlines, expired participants and the join decision.

## 8. Aggregation and result selection (P4-12: stable selection)

- **Merge order is authored source order — always.** Completion order is recorded as observed evidence but is **never decision-bearing** (not for merge order, not for selection content, not for `stage_locals` precedence). This is the enforcement of the J.2 determinism metadata (`seq`, `canonical_order`) and the replay anchor.
- **Keying:** participant results merge under their identity keys (`stage:<name>` / `tool:<target>#<index>`); duplicate targets are disambiguated by index, so identical tool invocations never overwrite each other (Commission §7 "no result overwrites").
- **`> aggregate` join stage:** merges upstream participant outputs into the join stage's outputs under the same keys and order, then executes its own invocations; its own results follow the existing sequential output contract.
- **Single-winner strategies (`first`, `any`):** the stage's primary output is the winner's result; the winner is recorded explicitly (`join_winner: <participant key>`) — "result selection is explicit and attributable" (WS4-D).
- **Set-valued strategies (`quorum_<n>`):** all successes merge (§3); membership is a set-valued result; per-run provenance records which participants contributed.
- `> deterministic` assertion (when authored): the coordinator asserts source-order merging and no completion-order influence; violation is a loud runtime error. Repeated execution of deterministic compositions yields identical selection and merge order (P4-12).

## 9. Determinism and replay contract (WS4-F, P4-10)

May vary between runs (recorded, non-authoritative): completion order, wall-clock timing, straggler post-join timing.
May **not** vary: strategy decision (given the same participant terminal statuses), merge order, selected result content, refusal attribution, participant keys, join-evidence structure. Replay reconstructs join semantics from the deterministic join-evidence record (D2 §8); refused/failed/abandoned participants remain attributable in replay evidence (Determination-consistent failure replay; replay never bypasses current governance).

## 10. Acceptance mapping

| Contract element | Commission tests | Gates |
|---|---|---|
| Default `all` (derived) | P4-03 | WS4-C |
| `any` | P4-04 | WS4-C, STG-01..07 (`any`) |
| `named` + `wait` | P4-05 | WS4-C |
| `quorum_<n>` + impossible quorum | P4-06, P4-09 | WS4-C |
| `first` | (Commission-adjacent; determination §3 row) | STG family |
| Timeout modes | P4-07 | D5 |
| Participant failure / refusal | P4-08, P4-11 | WS4-E |
| Stable selection / replay | P4-12, P4-10 | WS4-F |
| Sequential preservation | P4-01 | WS4-A |
| Isolation | — (D4 evidence) | WS4-D |

Each strategy row completes STG-01..STG-07 (parse → AST → EffectiveIR → materialisation → runtime consumption → replay → user evidence) before it may be classified RUNTIME-REALISED (Determination §10); D11/D12 matrices receive dated addenda with the execution evidence.

## 11. Authority decision inputs (explicit; none self-authorised)

| ID | Decision | Recommendation |
|---|---|---|
| **AI-1** | `all` case convention | Runtime normalises case-insensitively; documented authoring form uppercase `strategy ALL`; lowercase form remains unauthorable by lexer (no grammar change requested) |
| **AI-2** | Deferred cancellation with bounded drain as the WS-4 cancellation model | Adopt (§4); forced termination out of scope |
| **AI-3** | Level-I NAMED deferral | Confirm deferral (§6); NAMED satisfied at Level-S, the language's authored join surface |
| **AI-4** | Same-stage parallel+wait ambiguity → loud failure (v1) | Confirm (§6) |
| **AI-5** | `barrier` / `stage_order` remain REJECTED-LOUD / recorded-only (D2 §9) | Confirm DEFERRED-EXPLICIT dispositions |

No decision above requires grammar, parser, AST or EffectiveIR modification. Any Authority preference contrary to a recommendation will be implemented only upon separate issue.

---

*Prepared under the WS-4 commission and strategy-semantics determination. D3 recommends; the Authority disposes. All semantics trace to authored language constructs; source references verified 2026-12-13.*
