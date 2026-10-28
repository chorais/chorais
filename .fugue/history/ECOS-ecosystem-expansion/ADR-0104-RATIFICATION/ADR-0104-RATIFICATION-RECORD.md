# ADR-0104 Ratification Record

**Record status:** COMPLETED. The authority ratification act has occurred: **AD-ADR-0104-RATIFICATION-01** (Authority Date 2026-10-27). This record is the permanent authority record of ratification. Operational effects (ADR status flip, §1 disposition record, Filed footer stamp, README indexing, record/checklist completion, git commit of the ratification package) were executed 2026-10-27 per the ratification checklist and act §10 items 1–7.

**Prepared:** 2026-10-27 (Current Fugue Executor)
**Commission:** ADR-0104 Ratification Package Commission (chat direction)
**Precedent:** `ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md`, `ADR-0102-RATIFICATION/ADR-0102-RATIFICATION-RECORD.md`, `ADR-0103-RATIFICATION/ADR-0103-RATIFICATION-RECORD.md`

---

## Identification

| Field | Value |
|---|---|
| ADR Number | ADR-0104 |
| ADR Title | Resolution, Selection, Admission & Candidate Sets |
| Authority | figurativelycthulhu (Tech Lead) |
| Prepared Date | 2026-10-27 |
| Ratification Date | 2026-10-27 (AD-ADR-0104-RATIFICATION-01) |
| Status Change | Draft → Ratified (effected by AD-ADR-0104-RATIFICATION-01) |
| ADR File | `docs/adr/ADR-0104-resolution-selection-admission-candidate-sets.md` |
| ADR Status at Preparation | Draft (header `**Status:** Draft` L4; §1 status block L14–18: Draft, authority review required, not ratified; 1,469 lines after amendment) |
| ADR Status at Ratification | Ratified (L4; §1 status block; Filed footer stamp) |
| Depends On | ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102, ADR-0103 (header L7) |
| Blocks | ADR-0105, ADR-0106 (header L8) |

---

## Inputs Considered

### Commission Record

- `ADR-0104-DRAFTING/00-COMMISSION-RECORD.md` — ADR-0104 commission acceptance; the convergence-point ADR of the series, consuming Identity (ADR-0101), Capability/Trait (ADR-0102) and Resource (ADR-0103) without redefining any of them; drafting gated per commission §13 (draft manually supplied by authority; executor did not draft)

### Authority Discussion Inputs

- `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md` — Topic 5 Shared Understanding (primary architectural basis for selection, resolution, runtime admission, failure behaviour)
- `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md` — Topic 6 Shared Understanding (primary architectural basis for candidate sets and the language-surface boundary)

### Review Trail

- `ADR-0104-DRAFTING/ADR-0104-DRAFT-REVIEW.md` — verdict **PASS WITH AMENDMENTS**; amendment set A-1…A-15 (A-1…A-5 ratification-material; A-6…A-15 clarification)
- `ADR-0104-DRAFTING/ADR-0104-AMENDMENT-REVIEW.md` — verdict **PASS**: all fifteen amendments applied and verified at recorded line references; core architecture unchanged (§4, §4A, §5, §22 RA-1…RA-8 untouched); no contradiction against the ratified baseline; boundaries clean against ADR-0101/0102/0103/0105/0106, ADR-0096 and ADR-0006; structural checks passed; remaining concerns RC-1…RC-5 recorded as non-blocking

### Supporting Programme Artefacts

- `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` — ADR programme ordering (0101 → 0102 → 0103 → 0104 → 0105 → 0106)
- ECOS-E Preparatory Evidence Review D1–D7 — Topic 5 and Topic 6 evidence (D2 reviews; D3 blast radius; D4 Chord impact; D5 recommendation matrix; D6 implementation sequence; D7 readiness)
- `ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md`, `ADR-0102-RATIFICATION/ADR-0102-RATIFICATION-RECORD.md`, `ADR-0103-RATIFICATION/ADR-0103-RATIFICATION-RECORD.md` — structural precedent for this record
- `AD-ADR-0101-RATIFICATION-01`, `AD-ADR-0102-RATIFICATION-01`, `AD-ADR-0103-RATIFICATION-01` — predecessor ratification acts establishing the ratified foundation ADR-0104 consumes

### Consumed Ratified Baseline

- ADR-0006 Registry Version Compatibility Model — compatibility ownership consumed (§15A L1092)
- ADR-0095 Semantic Resolution Domains — four-domain model consumed; no collapse of its domains (§15A L996)
- ADR-0096 Deterministic Selection & Identity Freeze — composed, not weakened: determinism begins at Selection (§8.4), freeze requirements inherited (§15A L1016, L1028), replay identity remains ADR-0096-owned (§18)
- ADR-0097 RegistryHub Architectural Role — consumed (§15A L1032)
- ADR-0098 Semantic Resolution Participation Model — consumed (§15A L1042)
- ADR-0099 Common Resolution Vocabulary — Candidate / Candidate Set / Admission / Outcome admitted as existing vocabulary; §5.1/§5.2 are admitting definitions; no second Resolution introduced (§15A L1052)
- ADR-0100 Architectural Identity Model — A5 constraint recorded; no generic identity-resolution mechanism (§15A L1078)
- ADR-0101 Plugin Distribution, Manifest & Identity — Plugin / Manifest / Distribution / Identity / Registration consumed; §13 outcome positions consumed as binding inputs (§16)
- ADR-0102 Capability & Trait Architecture — matching and trait-filtering outputs consumed, not redefined (§17, §6.1, §7.1); capability dependencies consumed; scheduling ownership received (§15.4)
- ADR-0103 Resource Architecture — resource-filtering outputs consumed; §13A/§14/§14.1/§14.2 grants accepted (§18)

---

## Ratification Basis

**Candidate architecture.** Candidates are possibilities produced upstream: capability matching and trait filtering (ADR-0102) followed by resource filtering (ADR-0103) produce candidate possibilities; ADR-0104 owns neither filter and consumes their outputs (§7.1). The canonical stage model positions the full pipeline — Discovery → Matching → Filtering → Candidate Set → Selection → Resolution → Admission — with Discovery upstream and not owned, Scheduling following Admission, and Execution outside the ADR (§6.1). Candidate and Candidate Set are admitted as existing ADR-0099 vocabulary, with §5.1/§5.2 operating as admitting definitions rather than novel re-definitions (§15A L1052).

**Candidate Set architecture.** Candidate Sets are architectural concepts, not implementation details (AR-7 rejected, §22). The lifecycle is defined: Unrealised, Realised Empty, Realised (§7.3 L446–455). The frozen-at-selection posture is normative: candidate ordering is frozen at Selection and never refreshed mid-deterministic-stage; the frozen set is a replay input (§7.4, §13). Persistence posture is recorded: realised-snapshot persistence first, unrealised-set persistence deferred; rehydration under changed trust constitutes a new execution, not a continuation (§7.4 L486, L500). The interface posture (Realise, Refresh, Count, Select, Iterate, Aggregate, Map, Transform, traversal) is anticipated-not-ratified, with no API mandated, ordering by stable identity per ADR-0100/0101, and interface naming not ratified (§3A, §7.5).

**Selection architecture.** Selection is distinct from Matching (ADR-0102 boundary; §7.1) and from Resolution (§8 vs §9). Determinism begins at Selection: pre-selection stages (matching, filtering, candidate production) sit outside the ADR-0096 determinism chain; from Selection onward, equivalent inputs produce equivalent outcomes, including frozen candidate ordering (§7.4) and recorded tie-breaks (OQ-6) (§8.4 L589–597). Selection policy layers (Scena Intent, Governance, Node Defaults, Runtime Fallback) are recorded as received-not-mandated; layer precedence must be resolved and frozen before progression is deterministic (OQ-7), and tie behaviour composes with the ADR-0096 deterministic winner plus a recorded tie-break (OQ-6) (§8.5, OQ-6 L1415–1419).

**Resolution architecture.** Resolution finalises; it does not select. Resolution may fail — loud failure is the declared posture (§11.3 L745), and the estate fallback synthesis (`runtime_hub_fallback`) is identified as an FB-3 conflict routed to successor work (§11.5). ADR-0101 §13 outcome positions are consumed as binding inputs: resolution success is not guaranteed (13.1), no resolve-or-fail mandate (13.2), outcome classes Resolved / Fabricated / Deferred / Failed (13.3), and fabricated identities remain distinguishable from resolved identities (13.4) (§16 L1134–1147).

**Admission architecture.** Admission is distinct from Selection, Resolution, and Trust. Admission concerns are enumerated — reachability, existence, resource availability, trust, governance — with the inexpensive-first posture recorded as illustrative and no mandatory ordering imposed; basic checks may short-circuit (§10.4 L687). Trust and governance participate at admission through participation surfaces; ownership remains ADR-0105 (§10.4, §14.2, §19).

**Failure behaviour.** Failure outcomes are first-class (AP-6; AR-5 and AR-8 rejected, §22). Candidate failure is distinguished from resolution failure: candidate-level exhaustion progresses through the frozen ordering, and failure is declared only on Candidate Set Exhaustion (§11.4 L755–776). No-Candidate is a first-class outcome (Realised Empty, §7.3). The Prerequisites Unsatisfied placement records the ADR-0102 §12 Topic 2 leaning (lowering-time failure with a Prerequisites Unsatisfied style error, against late runtime discovery) as a received input, with final placement open under OQ-2 (§11.6 L809–814).

**Determinism.** Determinism is mandatory (AP-4). ADR-0096 remains authoritative and is not weakened: ADR-0104 inherits the ADR-0096 freeze requirements, including the deterministic winner with a recorded tie-break (§15A L1028); the determinism boundary is explicit — determinism begins at Selection (§8.4); policy precedence must be resolved and frozen before deterministic progression (OQ-7).

**Replayability.** Replay is mandatory (AP-5). Resolution decisions are reconstructable from the frozen selection composition (§13.3 L869) and recorded replay inputs (§13); replay uses the same logic as original execution (AR-6 rejected, §22); recording the tie-break alongside the frozen selection is confirmed consistent (OQ-6); replay-evidence ownership was granted by ADR-0103 §14 and accepted (§18); replay identity remains ADR-0096-owned (§18).

**Scheduling ownership.** Scheduling ownership was assigned to ADR-0104 by ADR-0102 §17/§17A (BC-2) and ADR-0103 §14, and is recorded as received and held (§15.4 L949–962). The deferral applies to the model, policy and algorithm only — not to ownership (§15.3 L939). The Topic 5 "When" outcomes (Execute, Queue, Pause, Backoff, Retry, Federate, Fail) are received-not-adopted; Scheduling ≠ Admission; the model question remains open under OQ-4.

**Boundary enforcement.** The baseline relationship is explicit (§15A L992–1112): ADR-0095 four-domain posture (L996); ADR-0096 composition with freeze requirements inherited (L1016, L1028); ADR-0097 role model (L1032); ADR-0098 participation machinery (L1042); ADR-0099 vocabulary admission with no second Resolution (L1052); ADR-0100 A5 constraint — no generic identity-resolution mechanism (L1078); ADR-0006 compatibility ownership (L1092). Relationships to ADR-0101, ADR-0102 and ADR-0103 are consumption-only (§16–§18), with the ADR-0103 grants explicitly accepted (§18 L1201). Trust ownership is untouched (§14.2, §19). Language surfaces are deferred (§7.5, §20). The consumption-inventory guardrail requires successor implementation work to inventory existing surfaces — selection precedence, evaluator package and pipeline stop, hub evaluator gating, compatibility gate shadow mode, distributed scheduler modules, replay verify-equality, raise-based failure recording — and consume or explicitly migrate them, with parallel mechanisms prohibited (§21 L1277–1303).

**Open items preserved.** OQ-1 through OQ-7 remain open and Deferred (L1375–1427), including the outcome taxonomy (OQ-2), the scheduling model (OQ-4), tie-break composition (OQ-6) and policy precedence (OQ-7). Ratification of ADR-0104 does not decide them.

---

## Authority Determination

*(Adopted by AD-ADR-0104-RATIFICATION-01, 2026-10-27.)*

ADR-0104: Resolution, Selection, Admission & Candidate Sets is hereby ratified.

ADR-0104 is adopted as part of the architectural baseline of Chorais as **Binding Architecture** for all successor Plugin Architecture work.

Upon enactment:

- ADR-0104 status moves from Draft to Ratified.
- ADR-0104 is indexed in `docs/adr/README.md`.
- ADR-0104 becomes binding baseline for its successor ADRs (ADR-0105, ADR-0106) and for future tranches and commissions that consume candidate, candidate-set, selection, resolution, admission, outcome, failure, frozen-selection, or replay architecture.
- ADR-0104 is consumed, not re-litigated, within successor work.

---

## Ownership

Upon ratification, ADR-0104 owns:

- **Candidate** — the Candidate concept as an upstream possibility produced by matching and filtering (§5.1, §7.1); ADR-0104 owns neither filter (§6.1, §7.1)
- **Candidate Set** — first-class architectural status (§5.2, §22 AR-7); lifecycle Unrealised / Realised Empty / Realised (§7.3); frozen-at-selection posture (§7.4); interface posture anticipated-not-ratified (§7.5); candidate-set collection semantics granted by ADR-0103 §14.2 and accepted (§18)
- **Selection** — the selection act distinct from matching (ADR-0102) and resolution (§8, §9); determinism boundary — determinism begins at Selection (§8.4); selection policy layers received-not-mandated with precedence open under OQ-7 and ties under OQ-6 (§8.5)
- **Resolution** — the finalisation act (§9); loud failure posture (§11.3); resolution behaviour positions per §12/OQ-2
- **Admission** — the admission act distinct from selection, resolution and trust (§10, §10.4, §14)
- **Outcome Production** — outcome classes (§11.2, §12); taxonomy open with received inputs (OQ-2)
- **Failure Outcomes** — first-class failure outcomes (AP-6; §22 AR-5, AR-8); candidate failure vs resolution failure (§11.4); FB-3 disposition (§11.5); Prerequisites Unsatisfied placement received, open under OQ-2 (§11.6)
- **Frozen Selection Composition** — what enters frozen selection composition (§13.3), granted by ADR-0103 §13A/§14 and accepted (§18)
- **Deterministic Replay Inputs** — replay inputs and replay evidence (§13, §18); replay identity remains ADR-0096-owned (§18)

---

## Explicit Non-Ownership

Upon ratification, ADR-0104 does not own:

- **Plugin / Manifest / Distribution / Identity / Registration** → ADR-0101 Plugin Distribution, Manifest & Identity (§16; §13.1–13.4 consumed as binding inputs; no redefinition)
- **Capability / Trait / Capability Matching / Capability Dependencies** → ADR-0102 Capability & Trait Architecture (§17; matching and trait-filtering outputs consumed at §6.1/§7.1, not redefined; Matching ≠ Selection, §22 RA-1)
- **Resource / Observation / Federation / Filtering / Freshness** → ADR-0103 Resource Architecture (§18; filtering outputs consumed; grants accepted; Filtering ≠ Selection, §22 RA-3)
- **Trust / Integrity / Governance Consequences** → ADR-0105 Provenance, Trust & Integrity (§14.2, §19; participation surfaces only — §10.4, §15A; trust does not own resolution, §22 AR-4)
- **Query Syntax / Collection Semantics / Grammar / Operators** → ADR-0106 Chord Query Surfaces & Collection Semantics (§20; language surfaces deferred §7.5; candidate-set interface naming not ratified §3A/§7.5)
- **Compatibility** → ADR-0006 Registry Version Compatibility Model (§15A L1092; no compatibility semantics redefined)

### Separately preserved positions

- **Scheduling ownership received, model deferred** — §15.4 records receipt from ADR-0102 §17/§17A (BC-2) and ADR-0103 §14; §15.3 defers model/policy/algorithm; OQ-4 open; Scheduling ≠ Admission; Topic 5 "When" outcomes received-not-adopted
- **FB-3 estate conflict** — §11.5 records the conflict between the ratified disposition (no silent fallback identity synthesis at resolution time) and the estate fallback synthesis at `chorais/execution/hub.py` L394–405 (`source="runtime_hub_fallback"`); routed to successor work; no implementation authorised or performed at preparation
- **Outcome taxonomy open** — §11.2/§12/OQ-2, with the ADR-0101 §13.3 taxonomy (§16) and the ADR-0102 §12 leaning (§11.6) received as inputs; ratification does not decide the taxonomy
- **Policy precedence open** — OQ-7 requires precedence resolution and freezing before deterministic progression; a recorded successor implementation obligation
- **No parallel mechanisms** — §21 consumption-inventory guardrail: existing selection/admission/compatibility/scheduling/outcome-recording surfaces are consumed or explicitly migrated
- **Rejected alternatives** — RA-1…RA-8 (§22) remain rejected: Matching ≠ Selection, Selection ≠ Resolution, Filtering ≠ Selection, trust does not own resolution, No-Candidate is a first-class outcome, replay uses the same logic as original execution, candidate sets are architectural, failure paths are first-class architecture

---

## Successor Relationships

ADR-0104 is the fourth of six planned ADRs in the Plugin Architecture programme record. Intended successors and specific architectural handoffs:

| Order | ADR | Scope | Handoffs from ADR-0104 |
|---|---|---|---|
| 1–3 (predecessors) | ADR-0101 Plugin Distribution, Manifest & Identity; ADR-0102 Capability & Trait Architecture; ADR-0103 Resource Architecture | Plugin/manifest/identity; capability/trait/matching; resource/observation/filtering | Ratified foundations consumed by ADR-0104 (§2, §15A, §16–§18) |
| 4 (this ADR) | ADR-0104 Resolution, Selection, Admission & Candidate Sets | Candidates, candidate sets, selection, resolution, admission, outcomes, failure behaviour, frozen selection composition, deterministic replay | Consumes ADR-0101/0102/0103; Blocks ADR-0105, ADR-0106 (header L8) |
| 5 | ADR-0105 Provenance, Trust & Integrity (not yet drafted) | Trust, integrity, governance consequences | Receives participation surfaces: trust and governance participate at admission (§10.4) and in the baseline relationships (§15A) without ownership transfer (§14.2, §19); owns pipeline trust/governance-consequence evaluation (ADR-0103 §14.1 grant preserved at §18); owns the FB-3 estate-conflict resolution destination (§11.5); owns the observation-transport integrity boundary inherited from ADR-0103 §11.6 |
| 6 | ADR-0106 Chord Query Surfaces & Collection Semantics (not yet drafted) | Query syntax, grammar, operators, collection semantics | Owns all language surfaces; ADR-0104 §7.5 candidate-set interface posture is anticipated-not-ratified and interface naming is not ratified (§3A, §7.5); ADR-0104 holds the candidate-set collection semantics granted by ADR-0103 §14.2 (§18) while language-level collection semantics remain ADR-0106-owned (§20) |

---

## Ratification Outcome

**RATIFIED — EFFECTIVE 2026-10-27.**

The authority act AD-ADR-0104-RATIFICATION-01 determined:

- ADR-0104 is adopted as part of the architectural baseline of Chorais as **Binding Architecture** for all successor Plugin Architecture work.
- The authority accepts that Matching ≠ Selection, Selection ≠ Resolution, and Filtering ≠ Selection remain mandatory architectural separations.
- The authority accepts Candidate, Candidate Set, Selection, Resolution, Admission and Outcome as first-class architectural concepts, and Failure Outcomes as first-class architectural outcomes.
- The authority accepts that determinism begins at Selection, with ADR-0096 remaining authoritative (act AP-R3), and that replayability is mandatory (act AP-R4).
- The authority accepts that Scheduling ownership belongs to ADR-0104 while the scheduling model and policy remain deferred (act AP-R5).
- The authority accepts the FB-3 disposition: fallback identity synthesis is incompatible with the ratified architectural direction; implementation remediation remains successor work (act AP-R6).
- The authority accepts the amendment package A-1…A-15; no ratification blockers remain.
- Architectural ownership and explicit non-ownership are recorded in act §6–§7 and mirror the Ownership / Explicit Non-Ownership sections of this record.
- ADR-0104 shall be consumed, not re-litigated, by ADR-0105–ADR-0106 (act §11).

Post-ratification actions (act §10 items 1–7) were executed 2026-10-27 per the ratification checklist.

---

**Discipline record:** the package was prepared without modifying the ADR, README, or git state. The commission's additional verification requirement was executed — all fifteen amendments (A-1…A-15) verified present in the live ADR at recorded line references, zero missing, zero partially applied, zero contradictions (sweep recorded in `ADR-0104-RATIFICATION-CHECKLIST.md`). Post-ratification effects (status flip, §1 update, Filed stamp, README entry, record/checklist completion, commit) were executed only upon AD-ADR-0104-RATIFICATION-01, which authorised them (act §10).