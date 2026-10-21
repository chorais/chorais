# WU-3 — Authority Re-Evaluation & Baseline Determination (ECOS-A)

**Work unit:** WU-3 — **resumed**. This is the return to WU-3 (ADR-0078 Ratification Package), not a new unit: the original WU-3 paused at its recorded checkpoint ("package awaits review + disposition … then the explicit Lift Hold / Extend Hold decision", `WU3-ADR-0078-RATIFICATION-PACKAGE.md` §13) pending the WU-3A→WU-3E evidence chain, which is now complete. Per the authority commissioning of 2026-10-16, WU-3 resumes as the Authority Re-Evaluation & Baseline Determination.

**Programme:** ECOS-ecosystem-expansion — Ecosystem Expansion
**Tranche:** ECOS-A — Stage & Action Semantics Unification
**DECOR anchor:** DECOR-ECOS.1
**Status:** Authority Work Unit — Re-Evaluation · Disposition Required · Successor Work Enabled · ECOS-A remains active
**Governance-only:** no code changes, no ADR changes, no refreeze, no retirement execution, no tranche/programme closure acts.

---

## 1. Executive Determination

The commissioning's success condition requires five conclusions. Each is evidenced:

1. **One semantic authority exists** — ADR-0094 (filed 2026-10-15) at contract level, `chord/ir/types.py` at type level (G2), ADR-0074 as semantic-model design authority (G1). (§5)
2. **One lowering authority exists** — the v1 lowering path (`chord/lowering/`), single-path verified post-convergence (WU-3E §7). (§7)
3. **One execution authority exists** — the executed v1 runtime spine via `run_chord_source` (`chord/bootstrap/run_chord.py:583`) sole entry, now carrying the assimilated v2 concept families; RuntimeLoopV2 remains tests-only/dormant. (§6)
4. **No hidden compatibility architecture exists** — prohibited-pattern sweep zero, deletions unshimmed, no new entry points (WU-3E §7; WU-3D AC2/AC3). (§8)
5. **The convergence strategy succeeded** — per its own success definition: WU-3D AC1–AC10 all met and independently validated by WU-3E. (§8)

**Determination: WU-3 is successfully re-evaluated. ECOS-A proceeds on the converged architecture as its working baseline (R5), and continuation to WU-4/WU-5/WU-6 and successor ECOS-A work is authorised (§11).**

The remaining open ruling is unchanged in structure and now fully evidenced: the **ADR-0078 disposition** (Posture A/B + package §12 items) → then the recorded **W-3 hold Lift/Extend decision**. The implementation hold remains in force for code implementation per its recorded scope (§11).

---

## 2. Evidence Consumed

All findings remain authoritative unless superseded by newer evidence (commissioning directive). Consumed in full-findings form:

| Evidence | Role in this re-evaluation |
|---|---|
| `WU1-SEMANTIC-MODEL-SURVEY.md` | Fork register (40 forks); G1–G6 gate context |
| `WU3-ADR-0078-RATIFICATION-PACKAGE.md` | The resumed unit's own findings: loss classes, §9 checklist, §10 governing answer, §11 conditioned text (C1–C5), §12 open items |
| `WU3A-PIPELINE-AUTHORITY-ASSESSMENT.md` | F1–F10, §13 Q1–Q7, §14 implications |
| `WU3B-CANONICALITY-RECONCILIATION-ASSESSMENT.md` | F1–F11, C1–C5 verdicts, Q1–Q7 dispositions, §12 implications, §13 questions |
| `WU3C-PIPELINE-CONVERGENCE-STRATEGY.md` | F1–F11, §9 retirement inventory, R1–R9 risks, §14 items, AC1–AC8 |
| `WU3D-CONVERGENCE-IMPLEMENTATION.md` | Scope executed, AC1–AC10 closure, §9 retirement candidates, §10 risks, §11 follow-on |
| `WU3E-POST-CONVERGENCE-VALIDATION.md` | Per-area verdicts, disposition recommendations, AC1–AC8, authority ruling of 2026-10-16 (§3.5) |
| `POST-CONVERGENCE-PIPELINE-MAP.md` | Single-authoritative-path statement (WU-3D AC9) |
| `programme-debt-register.md` (§A–§D) · `DECOR.md` (A-R1…A-R5) | Concern-routing mechanism; standing rulings |
| G1–G6 rulings (authority, WU-1 follow-on, recorded) | Re-evaluated in §4 |

---

## 3. Original WU-3 Re-Evaluation (R1)

Classification scheme: **Resolved** (the identified condition no longer exists, or the question it fed is answered and closed) · **Partially Resolved** (materially advanced, defined remainder persists and is routed) · **Still Active** (remains true; disposition open) · **Superseded** (corrected by newer evidence) · **Transferred** (ownership moved to another record/owner; no longer an ECOS-A open item).

### 3.1 WU-3 — ADR-0078 Ratification Package findings

| Ref | Finding (as recorded) | Classification | Post-convergence rationale & remainder |
|---|---|---|---|
| W3-1 | Three loss classes: type-erasure (`value_ir_to_primitive`, `lowering.py:230,262–264`); 36 field drops (22/28 stage, 3/7 invocation, 1/5 transition, 10/29 scena); vocabulary forks (`semantic_enforcement.py:200` rejects persona/cluster/custom; `semantic_projection.py:43` expects `provider`) | **Still Active (bounded)** | None remediated by WU-3D (outside its approved scope). The lossy v2 types remain dormant and non-authoritative under G2 — they cannot affect the executed path. Remediation path unchanged: ADR-0078 conditions C1/C2; v2 type remnants are retirement candidates gated on ADR-0078 ratification (WU-3D §9; WU-3C §9 #5) |
| W3-2 | Governing answer: as-found **NO**; conditionally **YES iff C1–C5** (§10) | **Still Active (decision pending)** | The answer stands unchanged — WU-3D added an authoritative lossless digest-chain demonstration but did not implement the L2 lossless type model or vocabulary convergence. The ratification decision (Posture A/B) is the open disposition this re-evaluation feeds |
| W3-3 | §9 checklist: losslessness NOT MET · vocabulary NOT MET · merge MET-WITH-CONDITIONS · round-trip MET (governance material) · digest surfaces NOT MET · status transition = the gate | **Still Active** | Re-validated as accurate post-WU-3D/WU-3E; digest-surface row materially advanced (W3-5). No checklist item changed status in code |
| W3-4 | Merge capability: v2 merge module empty; legacy L1 merger sole path; in-place-mutation defect `chord/lowering/scena_merge.py:201,226–233` | **Partially Resolved** | Empty v2 `scena_merge.py` deleted (WU-3D D6, dead code) — the gap's symbolic artefact is gone. L1 merger remains sole path (C3 reliance unchanged). The in-place-mutation defect remains unfixed, held for the implementation register per package §12 item 3 — confirmation pending within the ADR-0078 disposition |
| W3-5 | Digest surfaces: post-erasure digests; predicate-blind transition vector (`handoff.py:54–63,101`); names-only ordering digest | **Partially Resolved** | An authoritative lossless digest-chain state-transition model now exists in the runtime authority layer (`chorais/runtime/state_transition.py`: predicate kind/expression/raw + priority + topology) — deliberately unwired pending ADR-0078/WU-2 contract decisions (WU-3D §3, §10). C4 now has an authoritative in-repo demonstration. v2-side digests remain dormant post-erasure, retirement-gated |
| W3-6 | §12 open items: (1) Posture A/B; (2) digest terminal posture; (3) merger-defect register confirmation; (4) fabricated-default provenance | **Still Active** | All four constitute the pending WU-3 disposition itself. This re-evaluation re-validates their evidence base; resolving them is explicitly out of scope here (commissioning non-goal: no ADR acts) |
| W3-7 | §11 conditioned-ratification text (C1–C5) proposed, not applied | **Still Active (gate pending)** | Unmodified — zero ADR writes across WU-3A–3E. Remains the approval-gate candidate; C4's evidentiary basis strengthened by W3-5 |

### 3.2 WU-3A findings F1–F10

| Ref | Finding | Classification | Rationale & remainder |
|---|---|---|---|
| F1 | Executed spine is v1 end-to-end; X.11 documents v1; ADR-0074 declares v2 canonical (S2 conflict) | **Partially Resolved** | Interpretive conflict resolved: G1 (ADR wins) + WU-3B F6 chronology/lane-scope explanation. Architectural fact re-verified unchanged post-convergence (WU-3E §6). Remainder: X.11 blueprint correction, approval-gated (G1; ADR-0094 precondition) → FC-7 |
| F2 | pipeline_v2 born compiler-only (B2.4); never gained an execution consumer | **Resolved** | Question answered (AC1/AC2). Convergence direction chosen and executed: useful concepts assimilated into the authoritative path (WU-3D); remnants catalogued for retirement → FC-6 |
| F3 | runtime_v2 born spec-complete (B1.1); never gained a production caller | **Resolved** | Same shape as F2; RuntimeLoopV2 confirmed tests-only post-convergence (WU-3E §6); spine retirement candidates enumerated (WU-3D §9) |
| F4 | v2 compile input boundary empirically broken — `AttributeError` at `lowering.py:104` (providers dialect), before the schema gate | **Still Active** | Untouched by WU-3D (out of scope). Repair gated on the providers-dialect decision (Q1) + ADR-0078; debugger-envelope path remains broken-at-input (retirement candidate #9: repair-or-retire post-ADR-0078) |
| F5 | v2 type layer lossy: 21.4–80% field fidelity | **Still Active (bounded)** | As W3-1. Quantification stands; bounded by G2; remediation = ADR-0078 C1; remnants retirement-gated |
| F6 | v2 digests post-erasure; transition vector omits predicate; v1-side digests = live multi-role constellation | **Partially Resolved** | As W3-5. v1-side digest constellation unchanged and re-verified as the live authority (WU-3E §6) |
| F7 | Classification: pipeline_v2 = parallel + design-canonical-declared + partially adopted + locally abandoned + broken-at-input; runtime_v2 = fully-implemented dormant + design-canonical-declared | **Resolved** | The strategic fork this classification informed is decided: assimilation-based convergence executed (WU-3D) and validated (WU-3E). Post-convergence the classification simplifies: five concept families single-sourced; dormant remnants enumerated |
| F8 | S2 conflict is documentary AND functional | **Partially Resolved** | Documentary half resolved (WU-3B F6 + G1); functional half (input boundary) remains = F4 Still Active |
| F9 | Naming hazard: v2-named-but-wired surfaces; RuntimeLoopV2 unwired | **Superseded (in part); remainder active** | WU-3C F5 erratum corrected the wiring claim: `distributed_hooks_v2` NOT wired; `drift_detection_framework` is the CLI-consumed v2-named module. Hazard stands sharpened → FC-8 |
| F10 | All four strategic futures decidable; Option C aligns with every recorded ruling | **Resolved** | Authority selected the convergence path (assimilation family, Option C-consistent) by commissioning WU-3C→WU-3D; validated WU-3E. The option question is closed |

### 3.3 WU-3A §13 questions Q1–Q7

| Q | Question | Classification | Rationale |
|---|---|---|---|
| Q1 | Providers-bearing scena dialect — adapter vs model fix | **Still Active** | Decision pending (WU-3C R4); gates compile-input repair design; G3 constrains. Surfaces as an authority checkpoint within the ADR-0078/convergence record-level acts |
| Q2 | CLI `debug_plan` decorative v2 disposition | **Still Active** | Retirement candidate #2 (retire-or-re-home post-repair, authority) → FC-6 |
| Q3 | Empty `scena_merge.py` intent | **Resolved** | File deleted in WU-3D (dead code); question moot |
| Q4 | `_fallback_*` uncalled surfaces | **Still Active** | Retirement candidate #3 (G6 catalogue) → FC-6 |
| Q5 | Naming normalisation (`distributed_hooks_v2` / `drift_detection_framework`) | **Still Active** | → FC-8 |
| Q6 | Erasure/predicate remediation enumeration | **Resolved** | Enumerated in WU-3 §8/§11 (C1–C5); digest-chain half now demonstrated authoritatively (W3-5) |
| Q7 | RuntimeLoopV2 integration intent | **Resolved** | WU-3B Q7: intentional non-adoption / intentional-by-omission; convergence moots integration (spine not needed, WU-3C F9); module = retirement candidate |

### 3.4 WU-3B findings F1–F11

| Ref | Finding | Classification | Rationale & remainder |
|---|---|---|---|
| F1 | Canonicality grant singular, narrow, lane-scoped (ADR-0074, Proposed, lane B1) | **Resolved** | Historical question (C1) answered; record stands; no action outstanding |
| F2 | Grant conditional in five recorded ways | **Resolved** | C2 answered; the conditions remain tracked via the open items they condition (0078, X.11, 0074 status) |
| F3 | Canonicality never activated | **Resolved** | C3 answered. Post-convergence, activation is moot — the chosen path assimilates concepts into the executed stack rather than activating the v2 spine |
| F4 | Canonicality layered, never superseded; lane grant never revoked | **Partially Resolved** | Reconciliation understanding complete; the formal disposition of ADR-0074's status (Proposed, load-bearing ×2) remains an open authority fact → FC-5 |
| F5 | Integration designed → implemented (modules) → named → never scheduled → never executed | **Resolved** | C5 answered; trajectory established; the convergence decision supersedes the integration question |
| F6 | S2 contradiction fully explained by chronology + scope | **Partially Resolved** | Explanation complete (AC7); the X.11 correction it implies remains approval-gated → FC-7 |
| F7 | Batch-M AF-7 classification = most recent authoritative system-wide v2 posture statement | **Resolved** | Context established; ECOS convergence operated within it — concepts assimilated, v2 never promoted. Posture preserved |
| F8 | ECOS posture re-elevated ADR-0074 as design authority while preserving every open condition | **Partially Resolved** | The convergence condition is now satisfied (WU-3D/3E); ADR-0078 ratification + X.11 correction remain |
| F9 | The fork entered Fugue governance only at ECOS-A WU-1 | **Resolved** | The governance gap is now closed by the ECOS-A record set (WU-1 → this re-evaluation) |
| F10 | ADR-0072–0089 absent from `docs/adr/README.md` index | **Still Active** | → FC-4 (ADR index maintenance — minimum review set) |
| F11 | Q1–Q7 evidenced and disposition-ready | **Resolved** | Consumed by this re-evaluation (§3.3) |

### 3.5 WU-3B §13 questions remaining

| Q | Classification | Rationale |
|---|---|---|
| 1 — Why was the integration tranche never chartered? | **Resolved (closed as unrecoverable)** | Recorded as not recoverable from the record; mooted by the convergence decision |
| 2 — Intended fate of empty `scena_merge.py`? | **Resolved** | Moot — deleted (WU-3D) |
| 3 — Which Q6 path does authority select? | **Partially Resolved** | Direction decided (assimilation executed by authority commissioning, validated WU-3E); the formal canonicality record rides on the ADR-0078 ratification + draft-ADR filing acts (FC-10) |
| 4 — Does ADR-0074's Proposed status require resolution before/alongside 0078? | **Still Active** | → FC-5 (order is authority's to set; both orders recorded as possible) |
| 5 — X.11 correction: amendment or superseding record? | **Still Active** | → FC-7 (mechanism approval-gated either way) |
| 6 — Debugger/tooling family (ADR-0079/0080) inheritance? | **Still Active (flagged)** | Out of the runtime-fork scope; governance-maintenance visibility; noted for completeness |

### 3.6 WU-3C / WU-3D / WU-3E status confirmation

| Ref | Status |
|---|---|
| WU-3C F1–F3 (v2 distributed-shaped ≈38–41% of runtime family; zero sutarti coupling; real substrate v1-side and larger) | **Resolved** — commissioning question answered; facts stand |
| WU-3C F4 (assimilation feasibility: high for concepts, conditional for types, nil for compile entry) | **Resolved** — concepts assimilated (WU-3D); type conditionality = W3-1; compile entry = F4 |
| WU-3C F5 (erratum: `distributed_hooks_v2` not wired) | **Resolved** — erratum recorded; naming remainder → FC-8 |
| WU-3C F6 (`SealingEngineV2` cross-tier consumers) | **Transferred** — distributed surfaces Retain As-Is; disposition owned by substrate/HITL-4 coordination → FC-9 |
| WU-3C F8/F9 (Minimal-first; spine not needed) | **Resolved** — executed and confirmed by WU-3D/WU-3E |
| WU-3C F10 (`assembly_lowering` only production-soaked pipeline_v2 component) | **Resolved** — retention confirmed (untouched by WU-3D) |
| WU-3C F11 (five-key distributed model shared; fabricated defaults must not survive) | **Still Active** — carriage decision is a WU-2/WU-4+ contract-design item; fabricated defaults live in dormant code, retirement-gated |
| WU-3D AC1–AC10 | **All Met** (§231–245) and independently validated by WU-3E (§2, §7) |
| WU-3D §9 retirement candidates | **Transferred** to the retirement stream → FC-6 (per-item G6 disposition) |
| WU-3E verdicts (XM8 Expected Freeze Event; CLI Mode B obsolete test assumption; timeouts non-material; single-pipeline PASS) | **Stand** — recorded, with the 2026-10-16 XM8 ruling verbatim in WU-3E §3.5 |

**Still-active set (AC6):** W3-1/2/3/6/7 · F4/F5/F8(W3-1-bound) · Q1/Q2/Q4/Q5 · WU-3B F4/F6/F8 · WU-3B §13 Q4/Q5/Q6 · WU-3C F11 — every item either bounded by G2, routed as a forward concern, or constituting the pending ADR-0078 disposition itself.

---

## 4. G-Series Re-Evaluation (R2) — Current Authority Positions

| Ruling | Recorded position (original) | Current authority position (post-WU-3D/WU-3E) | Disposition |
|---|---|---|---|
| **G1 — Runtime Authority** | ADR-0074 is authoritative; Runtime Loop v2 is the canonical execution spine; RuntimeStage/RuntimeTransition/RuntimeScena = shared execution-contract anchor | ADR-0074 remains authoritative as the **semantic-model design authority** (lane-scoped grant, WU-3B; status housekeeping → FC-5). The "v2 as execution spine" clause is operatively resolved by the recorded WU-3D authority direction: *the executed pipeline remains the authoritative pipeline; the dormant pipeline converges into it* — assimilation-not-adaptation. The v2 spine was never promoted; its concepts were brought into the authoritative path. RuntimeStage/RuntimeTransition/RuntimeScena stand as the shared execution-contract anchors (contract-level unification, WU-3C F9). X.11 correction remains approval-gated (FC-7) | **Carried** — refined by the recorded WU-3D direction; no re-litigation |
| **G2 — Pipeline Canonicality** | pipeline_v2 non-authoritative until ADR-0078 formally ratified; `chord/ir/types.py` semantic authority; lossy-field finding standing until resolved | Unchanged and strengthened: five concept families now have exactly one authoritative implementation each; the lossy v2 types remain dormant and non-authoritative; the conditioned-ratification answer (W3-2) and C1–C5 stand; an authoritative lossless digest-chain demonstration now exists (W3-5) | **Carried unchanged** |
| **G3 — Invocation Semantics** | Provider invocation remains out-of-band binding material; canonical kinds {tool, persona, cluster, memory, custom}; action semantics vs provider-binding semantics separate | Unchanged — WU-3D did not touch invocation kinds (vocabulary convergence pending ADR-0078 C2). WU-3E's CLI Mode B finding does not interact with G3 (trace surface, not an invocation kind) | **Carried unchanged** |
| **G5 — Boundary Alignment** | Converge at the bridge boundary (`sutarti_bridge`); one external semantic contract, multiple internal implementations | Unchanged — sutarti untouched by convergence (WU-3D scope exclusion, verified). WU-3C F1 (zero sutarti–v2 coupling) confirms boundary cleanliness. The v2 lowering input-dialect question (WU-3A §14.4) belongs in the same convergence-at-the-boundary treatment during contract design | **Carried unchanged** |
| **G6 — Disposition Candidates** | No retirements authorised; candidates catalogued; contract design, not codebase reduction | WU-3D enacted only dead-code removals within its approved scope (empty `scena_merge.py`, dead `ordering.py` post-retargeting, dead helpers). The retirement candidate inventory is now complete and enumerated (WU-3D §9 + WU-3C §9), awaiting per-item authority disposition → FC-6 | **Carried** — inventory now disposition-ready |

*(G4 — grammar-pin items — excluded per the commissioning's G-series list; no grammar action authorised; posture unchanged.)*

---

## 5. Canonicality Determination (R3) — Authoritative Semantic Authority

**The working semantic baseline for WU-4+ is:**

| Level | Authority | Basis |
|---|---|---|
| Contract | **ADR-0094** — Unified Stage & Action Semantic Contract (filed 2026-10-15) | The contract of record for ECOS-A; ECOS-A Exit Expectation 1 anchor |
| Type | **`chord/ir/types.py`** | G2 semantic authority; unchanged by convergence |
| Design | **ADR-0074** — semantic-model design authority | G1; lane-scoped grant (WU-3B); status housekeeping → FC-5 |
| Working material | WU-2 semantic contract draft · WU-3 conditioned-ratification package (pending disposition) | Anchored on the three authorities above |
| Working contract target | The WU-2 draft as converged against the post-WU-3D architecture | The single authoritative Stage & Action semantic contract (ECOS-A mandate) |

**Explicitly non-authoritative (G2 continues):** `StageIRv2`, `InvocationIRv2`, `TransitionIRv2`, `ScenaIRv2`, `MetadataV2` and all `chord/pipeline_v2` types — dormant, lossy, retirement-gated on ADR-0078 ratification.

---

## 6. Runtime Authority Determination (R3)

**The authoritative runtime is the executed v1 spine, now carrying the assimilated v2 concept families:**

- **Sole entry point:** `run_chord_source` (`chord/bootstrap/run_chord.py:583`) — verified single post-convergence (WU-3E §7); no new entry points created (WU-3D AC3).
- **Authoritative implementations** (`chorais/runtime/`): the pre-existing spine (`admissibility.py`, `runtime_classes.py`, `runtime_loop.py`, `stage_executor.py`, `transition_router.py`) plus the assimilated families — `canonical.py` (compact canonical JSON/digest), `error_registry.py` (error-family registry + recoverability classification), `admissibility.RECOVERY_ACTION_*` (recovery ladder vocabulary), `runtime_classes.canonical_payload/canonical_error` (spine payload/error canonicalisation), and `state_transition.py` (lossless digest-chain state transitions — **authoritative implementation, deliberately unwired** pending ADR-0078/WU-2 contract decisions; consumed only by its unit test; documented as unwired, WU-3D §10).
- **Non-authoritative / dormant:** `RuntimeLoopV2` and the runtime v2 spine family (8 modules) — tests-only consumers, zero production callers (WU-3A F3 re-verified WU-3E §6); retirement candidates → FC-6.
- **No second execution path, no hidden v2 path, no compatibility layers** (WU-3E §7; WU-3D AC2/AC3/AC4).

---

## 7. Lowering Authority Determination (R3)

**The authoritative lowering path is the v1 lowering layer:**

- **`chord/lowering/`** — including L1-authoritative fragment merge (`scena_merge.py`, sole merge path; C3 reliance unchanged) and the retained `assembly_lowering` (the only production-soaked pipeline_v2 component, WU-3C F10).
- **Single lowering authority verified** post-convergence (WU-3E §7): one lowering path, one execution path, one entry point; pipeline_v2 lowering remnants (`types.py`, `lowering.py`, `projection.py`, `semantic_projection.py`, `semantic_enforcement.py`, `handoff.py`, CLI `compile_scena_ir_v2` entry) are non-authoritative dormant surfaces — retire-or-repair gated on ADR-0078 + the providers-dialect decision → FC-6.
- **Convergence rule upheld:** new behaviour landed in the authoritative lowering path, not in compatibility layers (WU-3D Rules 1–4; prohibited-pattern sweep zero).

---

## 8. Convergence Assessment (R4)

| Success dimension | Verdict | Evidence |
|---|---|---|
| Useful concepts survived | **MET** | 6 code-level + 5 documented assimilations (WU-3D §3): canonical family, spine payload/error canonicalisation, error-family registry, recovery vocabulary, lossless digest-chain transitions; deferred concepts (D5 planner/merge-ordering) evidence-documented under SC2 |
| Duplication reduced | **MET** | −2 modules, −11 local helper definitions, 9 ladder literals → 4 authoritative constants; five concept families single-sourced (WU-3D §6; AC7/AC8) |
| Authority ambiguity reduced | **MET** | One authoritative implementation per family; dormant modules import FROM the authority, never the reverse (WU-3D AC4); single-pipeline verification PASS (WU-3E §7); canonicality ambiguity measurably reduced (WU-3E §6) |
| Behaviour preserved | **MET** | Phase-gated waves green throughout; final wave 216 passed + 116 passed (+53 subtests) incl. x140/x141 freeze gates, replay goldens, x27 sealing; full run 18,696/18,701 with both failures test-assertion-level (freeze pin + stale pin) — zero behavioural defects (WU-3E F1/F9); digest byte-equivalence (WU-3D §8) |
| No hidden compatibility architecture | **MET** | Prohibited-pattern grep (`v2_wrapper/v2_adapter/v2_bridge/legacy_forwarder/temporary_alias`) zero hits; deletions unshimmed (module deleted, not forwarded); no new entry points (WU-3E §7; WU-3D AC2/AC3) |

**Determination: the convergence strategy succeeded on every dimension of its own success definition.** The desired end state holds: one authoritative lowering path, one authoritative execution path, one authority chain — multiple useful v2 ideas retained, minimal surviving v2 infrastructure.

---

## 9. Forward Concerns

Recorded per the commissioning: non-blocking items become **Forward Concerns** via the normal Fugue concern-routing mechanism; they are **not** open blockers, incomplete ECOS-A work, or failed acceptance criteria. Routed into `programme-debt-register.md` **§E** (this session; provenance per row).

| FC | Item | Interim classification | Owner / destination | Provenance |
|---|---|---|---|---|
| FC-1 | **XM8 re-freeze** — hash reconciliation of the six drifted files + later-tranche accumulation | Expected Freeze Event | ECOS **programme closure** (see XM8 Treatment below) | WU-3E §3 + authority ruling 2026-10-16 |
| FC-2 | **S7 stale fabricated-surface pin** (`handle_cognition_trace`) | Known-Red Test Debt until remediated | **ECOS-D** — see S7 Treatment below | WU-3E §4 |
| FC-3 | **x4914 timeout** — cap-limited aggregate battery; constituents pass | Non-material; optional runner-config item | Verification-suite owning authority (§B2 fastlane owner) | WU-3E §5 |
| FC-4 | **ADR index maintenance** — ADR-0072–0089 absent from `docs/adr/README.md` | Governance-records maintenance (approval-gated protected area) | Governance/records maintenance authority | WU-3B F10; WU-3C R9 |
| FC-5 | **ADR-0074 status housekeeping** — `Proposed` since 2026-05-31, load-bearing ×2 (G1 anchor; ADR-0094 spine) | Open authority fact; non-blocking (G1 gives operative authority) | Authority (may ride with the ADR-0078 disposition) | WU-3B F6; WU-3C R8 |
| FC-6 | **Retirement stream candidates** — runtime v2 spine ×8 + `sealing_v2` cross-tier + `distributed_hooks_v2`; b12/b13 suites; `runtime/__init__.py` v2 import lines (x140/x141-gated); compiler `pipeline_v2` remnants (broken compile entry, `_fallback_*`, CLI `debug_plan`); D1-extension consolidation instances (`tool_invoker` ×19 sites etc.) | Catalogued, not enacted — per-item G6 authority disposition | Authority, per item | WU-3D §9; WU-3C §9; WU-3A Q2/Q4 |
| FC-7 | **X.11 Runtime Wiring Blueprint correction** — v1 hot path documented; ADR-0094 precondition | Approval-gated follow-on (G1) | Authority | WU-3A F1/S2; WU-3B §13 Q5 |
| FC-8 | **Naming normalisation** of v2-named surfaces (`distributed_hooks_v2` export hazard; `drift_detection_framework` v2-named-but-wired) | Documentation/naming follow-on (Q5) | Authority (may combine with FC-6 acts) | WU-3C F5 erratum; WU-3B Q5 |
| FC-9 | **Distributed-shaped v2 surfaces** (`distributed_hooks_v2` entire; `sealing_v2:153–467`) — x27 cross-tier consumers | Retain As-Is in ECOS-A; disposition owned by substrate/HITL-4 coordination (ECOS Q5/Q7 boundaries) | HITL-4 / substrate coordination | WU-3C F6/R5/R6 |
| FC-10 | **ADR-DRAFT-PIPELINE-CANONICALISATION-CONVERGENCE filing** — number assignment, review, filing | DRAFT — NOT RATIFIED; approval-gated | Authority (ADR-0094 precedent) | WU-3C deliverable 2 |

### 9.1 XM8 Treatment (per commissioning)

- **Classification:** Expected Freeze Event — no contrary evidence exists (all 6 failures are hash mismatches only; 403 membership subtests + both determinism tests pass; WU-3E §3).
- **Programme-close ownership:** ECOS **programme closure** owns reconciliation — consolidated authority-owned re-freeze recommended (P7 precedent); staged per-tranche events remain the programme-closure authority's alternative.
- **Current drift scope (day-one complete):** six files — `chorais/runtime/{admissibility,runtime_classes,runtime_loop,stage_executor,transition_router}.py` (WU-3D-authorised modifications) + `chord/ir/builder.py` (pre-existing `994901bf` one-line docstring-path drift, 2026-10-15) — plus later-tranche accumulation.
- **Expected future reconciliation:** authority-owned re-freeze at programme closure, with the `994901bf` correction recorded in the scope list so the scope is complete on day one (WU-3E §12 Q5). **No refreeze, no hash updates, no manifest changes now.** §C5 freeze discipline remains in force (any pinned change breaks loudly); §B15 (xm8 manifest owning authority UNKNOWN) stands noted, never invented.

### 9.2 S7 Treatment (per commissioning)

- **WU-3E classification reviewed and accepted:** `handle_cognition_trace` = **Legitimate Surface** (real logic `chorais/cli/cognition_integration.py:714–796`, wired `:807–808`, Batch-P-authorised P-R6 D3/P-R7/P4/P-R9, consumed by the passing P3 trace-persistence suite); failing assertion = stale Batch-M S7 pin (`tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py:493–500`); the three sibling symbols are genuinely absent — the pin is 3/4 correct.
- **Determination:** routed as a **Forward Concern → ECOS-D** (option (a), the WU-3E-recommended route), joining the §A1 CLI Mode B family (A-R2 destination). Interim status: **Known-Red Test Debt** until remediated. The immediate minimal authority grant (option (b)) remains available but is **not exercised**.
- **Remediation candidate (not implemented):** the WU-3E §4.8 three-part amendment — remove `handle_cognition_trace` from the S7 tuple; correct the docstring (:6–8); add a dated supersession note (Batch-O precedent).
- **Blocking status:** non-blocking for ECOS-A progression.

### 9.3 Pending authority checkpoints (not forward concerns — the gate itself)

1. **ADR-0078 disposition** — Posture A (ratify now conditioned on C1–C5, per the package recommendation) vs Posture B (defer until implementation evidences C1–C4), plus package §12 items 2–4 (digest terminal posture; merger-defect register confirmation; fabricated-default provenance).
2. **W-3 hold Lift/Extend decision** — per the recorded exit condition: ADR-0094 FILED ✓ · ADR-0078 package prepared ✓ · ADR-0078 reviewed/dispositioned *(pending)* → explicit authority decision.
3. **Providers-dialect decision** (WU-3A Q1 / WU-3B Q1) — gates the compile-input repair design; rides with the ADR-0078/convergence record-level acts.

---

## 10. Successor Work Baseline (R5)

**ECOS-A proceeds from the converged architecture.** Explicitly:

- The pre-convergence architecture (parallel v2 lanes as a live architectural question) is **no longer the working baseline**. Dormant v2 remnants exist only as catalogued retirement candidates (FC-6) bounded by G2.
- The working baseline is the architecture recorded in §5–§7: one semantic authority (ADR-0094 + `chord/ir/types.py` + ADR-0074 design authority), one lowering authority (`chord/lowering/`), one execution authority (the v1 spine with assimilated concept families), one entry point, no compatibility architecture.
- WU-2 contract material carries forward anchored on this baseline; the WU-1 fork register's open semantic forks are reconciled through the contract against these authorities, not against the dormant v2 surfaces.
- Assimilated concept families (`canonical.py`, `error_registry.py`, recovery vocabulary, `state_transition.py`) are part of the baseline — `state_transition.py` remains unwired by design until the ADR-0078/WU-2 contract decisions wire it.

---

## 11. WU-4+ Authorisation

**Authorised: ECOS-A may proceed to WU-4, WU-5, WU-6, and successor ECOS-A work units, on the converged baseline (§10).**

Boundary (unchanged from the recorded rulings):

- The **implementation hold (W-4)** remains in force for code implementation per its recorded scope: code, runtime, compiler, lowering, execution-surface, and semantic-convergence implementation.
- The hold does **not** apply to: analysis, survey work, ADR preparation, ratification packages, governance material, evidence gathering, contract refinement — provided those activities remain non-implementing.
- **Hold exit condition (unchanged):** ADR-0094 FILED ✓ ∧ ADR-0078 package prepared ✓ ∧ **ADR-0078 reviewed/dispositioned (pending)** → explicit authority decision between Lift Hold / Extend Hold. The ADR-0078 disposition (§9.3) is therefore the next authority checkpoint on the path to implementation WUs.
- WU-4+ content and sequencing are set by authority commissioning as usual; nothing in this re-evaluation pre-defines them.

---

## 12. Authority Statement

Recorded under the authority commissioning of 2026-10-16 (figurativelycthulhu, Tech Lead) — WU-3 resumed as Authority Re-Evaluation & Baseline Determination following completion of WU-3A–WU-3E. Determinations are evidence-derived from the WU-1→WU-3E record per the commissioning directives; rulings not explicitly commissioned (the ADR-0078 disposition and the hold Lift/Extend decision) remain reserved to authority and are surfaced in §9.3.

**It is determined that:**

1. The five success-condition conclusions hold (§1): one semantic authority, one lowering authority, one execution authority, no hidden compatibility architecture, convergence succeeded.
2. The original WU-3/3A/3B findings are classified per §3: the strategic and architectural questions are **resolved**; the remaining active set is bounded by G2, routed as forward concerns, or constitutes the pending ADR-0078 disposition itself.
3. G1, G2, G3, G5, G6 carry at their current positions (§4); G4 remains excluded/unchanged.
4. The canonicality baseline for WU-4+ is §5–§7; the successor baseline is the converged architecture (§10).
5. The convergence strategy succeeded (§8); ECOS-A continues on it (§11).
6. XM8 is treated as an Expected Freeze Event with programme-close ownership, six-file day-one drift scope, and no refreeze now (§9.1).
7. S7 is routed as a Forward Concern to ECOS-D, interim Known-Red Test Debt (§9.2).
8. Forward concerns FC-1…FC-10 are catalogued in `programme-debt-register.md` §E; none blocks ECOS-A progression.
9. The next authority checkpoint is the **ADR-0078 disposition** (Posture A/B + package §12 items) → then the **W-3 hold Lift/Extend decision** (§9.3, §11).

**Constraints honored (record):** governance-only — zero code/test/ADR/manifest changes; no refreeze; no retirement execution; no closure acts; G1–G6 not re-litigated; commit deferred to tranche-close. Writes this session: this deliverable + `programme-debt-register.md` §E + `session-log.md` entry.

---

## Acceptance Criteria Closure

| AC | Requirement | Verdict | Where |
|---|---|---|---|
| AC1 | Authority re-evaluates the original WU-3 findings using post-convergence evidence | **MET** | §3 (WU-3, WU-3A F1–F10 + Q1–Q7, WU-3B F1–F11 + 6 questions, WU-3C/D/E confirmation) |
| AC2 | Authority establishes the current authoritative architecture | **MET** | §5–§7, §10 |
| AC3 | Authority records a single execution authority | **MET** | §6 |
| AC4 | Authority records a single lowering authority | **MET** | §7 |
| AC5 | Authority records a single semantic authority | **MET** | §5 |
| AC6 | Authority determines which original findings remain active | **MET** | §3 (still-active set enumerated and routed) |
| AC7 | Authority classifies non-blocking items as Forward Concerns where appropriate | **MET** | §9 (FC-1…FC-10 + register §E) |
| AC8 | Authority determines whether ECOS-A may continue to successor work units | **MET** | §10–§11 (authorised on the converged baseline) |

---

## Authority Ratification (2026-10-16)

The determinations in this deliverable were **ratified by authority** on 2026-10-16 (direction received from figurativelycthulhu, Tech Lead, following the WU-3 completion report). Authority outcomes of record (identifiers authority-supplied, reproduced verbatim):

- **AO-1** Single Semantic Authority — ADR-0094 · `chord/ir/types.py` · the G2 authority chain.
- **AO-2** Single Lowering Authority — `chord/lowering/`.
- **AO-3** Single Execution Authority — `run_chord_source` → `DefaultRuntimeLoop`.
- **AO-4** Convergence Strategy Successful — the WU-3D assimilation model is validated; authority accepts **Assimilation — not Promotion, not Compatibility — as the correct convergence pattern**.
- **AO-5** No Hidden Compatibility Architecture — revalidated by WU-3E; no further investigation required.

Further determinations of record: WU-3 investigation stream and WU-3 Authority Re-Evaluation **COMPLETE**; **ECOS-A ACTIVE** — remains open, with no tranche-close or programme-close authorised; **WU-4+ authorised** subject to hold state. The **ADR-0078 disposition** (Posture A conditional ratification vs Posture B deferred ratification, plus remaining package §12 items) is the **sole remaining active authority item** — the next checkpoint and the gate before implementation-hold reconsideration. Implementation hold **remains in force** until that disposition completes; analysis, planning, governance, contract work, and WU-4/WU-5 preparation remain authorised. Register §E routes were accepted verbatim as Forward Concerns (FC-E1–FC-E3 explicit; FC-E4–E10 continue routing exactly as recorded in §E).

Recorded at: `DECOR.md` addendum "Authority Baseline Ratification — WU-3 Checkpoint (2026-10-16)" · `session-log.md` (Authority Checkpoint entry, 2026-10-16) · `programme-debt-register.md` §E provenance note. This addendum is a verbatim-record of the ratification; no determination above was altered by it.

*End of WU-3 re-evaluation. WU-3 stands successfully re-evaluated; ECOS-A continues to WU-4+ on the converged baseline. Next authority checkpoint: ADR-0078 disposition → hold Lift/Extend decision.*