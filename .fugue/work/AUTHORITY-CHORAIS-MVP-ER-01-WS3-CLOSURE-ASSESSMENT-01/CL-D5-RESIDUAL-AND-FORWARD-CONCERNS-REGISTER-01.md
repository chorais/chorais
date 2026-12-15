# CL-D5 — Residual and Forward Concerns Register

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01 (§5–§7, §11 CL-D5)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-3
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-15 · **Implementation authority:** NONE

> **Posture.** This is the complete WS-3 concern inventory per commission §5–§6. No concern is silently closed, merged or reassigned; every field is recorded; the twelve-field schema of §6 is applied to every entry. The authoritative owning register remains `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (rows R-01..R-26); this document consumes it and does not supersede it. Underlying records win on contradiction.

---

## A. Mandatory population (commission §5)

### A1. RC-WS3A-1 — Authoring ergonomics (register R-12)

| Field | Entry |
|---|---|
| Identifier | RC-WS3A-1 |
| Origin | WS3-A final acceptance (AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01) |
| Current status | OPEN, DEFERRED |
| Owner | Declared-binding language phase (successor Chord language work) |
| Destination | Declared-binding language phase |
| Priority | Low–Medium |
| Evidence | WS3-A acceptance package; folded into WS3-B scope for the binding contract, ergonomics deferred |
| Acceptance consequence | None blocking WS-3 closure; carried as a language-surface concern |
| Reconsideration trigger | Any declared-binding syntax or authoring-surface proposal; WS-5 dependency review |
| Closure criteria | Ergonomics surface designed and accepted under the language-phase commission |
| Required Authority action | None now; destination commission when the language phase is opened |
| Fugue reference | FCQR Stream G row RC-WS3A-1 (row destination still reads "→ WS3-B"; currency correction recommended — CL-D6 §F3) |

### A2. RC-WS3A-2 / MVP-GOV1-01 — Governance boundary (register R-13, R-15)

| Field | Entry |
|---|---|
| Identifier | RC-WS3A-2 (≡ MVP-GOV1-01) |
| Origin | WS3-A acceptance governance-boundary residual; MVP-GOV1-01 lineage |
| Current status | OPEN |
| Owner | MVP governance commissioning (MVP-GOV1) |
| Destination | MVP-GOV1-01 governance commission |
| Priority | Medium |
| Evidence | WS3-A/B/D governance evidence (governance-safe binding; refused values never disclosed — CLI-A11/CP-06/SP-H4-04); boundary generality remains unformalised |
| Acceptance consequence | Bounds the generality of the WS3-D1 governance classification (CL-D1 qualification) |
| Reconsideration trigger | MVP-GOV1 commissioning; any governance-mechanism change |
| Closure criteria | Governance boundary formalised and accepted under MVP-GOV1 |
| Required Authority action | None now |
| Fugue reference | FCQR Stream G row RC-WS3A-2 (destination "MVP-GOV1-01" — accurate) |

### A3. RC-WS3C-2 — Chord language evolution (register R-22)

| Field | Entry |
|---|---|
| Identifier | RC-WS3C-2 |
| Origin | WS3-C acceptance |
| Current status | OPEN |
| Owner | Chord language evolution (successor) |
| Destination | Chord language evolution; consult alongside RC-WS4-6 / RC-FCP-1B in FCQR Stream G |
| Priority | Low |
| Evidence | WS3-C accepted typed interpolator/filter consumption; language-surface generalisation deferred |
| Acceptance consequence | None blocking WS-3 closure |
| Reconsideration trigger | Any interpolation/filter language-surface proposal |
| Closure criteria | Language surface accepted under a language-evolution commission |
| Required Authority action | None now |
| Fugue reference | **NO dedicated Fugue row found** (CL-D6 §F1 recommends an Authority-directed entry) |

### A4. RC-WS3C-3 — Maintenance / test-estate triage (register R-23)

| Field | Entry |
|---|---|
| Identifier | RC-WS3C-3 |
| Origin | WS3-C acceptance; ledgered accepted-as-drift legacy test population |
| Current status | OPEN, explicitly owned |
| Owner | Separate maintenance / test-estate triage commission |
| Destination | Maintenance/test-estate triage |
| Priority | Medium (test-estate hygiene) |
| Evidence | Golden single failure (`test_registry_golden.py::test_persona_short_and_namespaced_forms_resolve_to_same_identity`, ledgered in `chord-test-all-failures.json`) + `-k`-filtered legacy failures (HITL-3 M/N, admission pipeline, roundtrip G26); reproduced identically in the 2026-12-15 battery (CL-D3 §1) — NOT a WS-3 regression |
| Acceptance consequence | None blocking WS-3 closure; population excluded from the consolidated re-freeze scope (XM8-D8 condition 3) |
| Reconsideration trigger | Any test-estate or golden-registry maintenance commission |
| Closure criteria | Ledgered population triaged to green or re-attributed under a maintenance commission |
| Required Authority action | None now |
| Fugue reference | **NO dedicated Fugue row found** (CL-D6 §F1) |

### A5. RC-WS3D-1 — Runtime Resilience (register R-24)

| Field | Entry |
|---|---|
| Identifier | RC-WS3D-1 |
| Origin | WS3-D hardening (ADDENDUM WS3-D-H1 §6); recovery architecture investigation H1 |
| Current status | OPEN, DEFERRED TO RUNTIME RESILIENCE COMMISSIONING |
| Owner | Chorais Runtime Resilience successor tranche (adopted as destination by CAND-0162 ratification D-7; tranche NOT opened) |
| Destination | Chorais Runtime Resilience successor tranche/workstream |
| Priority | HIGH |
| Evidence | ADR-0162 ACCEPTED AND ARCHITECTURALLY RATIFIED, IMPLEMENTATION PENDING; D-1..D-7 determinations; REC-P1..P8 principles; REC-01..REC-14 / REC-G1..G12 future acceptance family — all specified, not demonstrated; no recovery implementation authorised or performed |
| Acceptance consequence | None blocking WS-3 closure; blocks any recovery capability claim (REC-P1/P2/P3 govern) |
| Reconsideration trigger | Runtime Resilience commissioning; any recovery/checkpointing proposal |
| Closure criteria | Recovery capabilities implemented and accepted under the Runtime Resilience commission |
| Required Authority action | None now; Runtime Resilience commissioning remains separately reserved |
| Fugue reference | **NO dedicated Fugue row found** (CL-D6 §F1; ratification disposition §9 requires reconciliation with Fugue future-concern conventions before any new record) |

### A6. H4 residual — RC-CLI-A16-1 (register R-26)

| Field | Entry |
|---|---|
| Identifier | RC-CLI-A16-1 (CLI-A16 residuals R1–R4) |
| Origin | H4 CLI alignment implementation (WS3-D-H4) |
| Current status | OPEN — PASS WITH RESIDUALS preserved; NOT promoted to unconditional PASS (H4 CLI Acceptance Disposition §3/§6) |
| Owner | CLI maintenance or successor commission |
| Destination | CLI maintenance or successor |
| Priority | Low (recorded: no behavioural defect in the ratified scope) |
| Evidence | H4-D5 fail-explicit formatter assessment; R1/R2 out-of-schedule/pinned pending separate approval; R4 ratification reserved to the final WS-3 preservation act; R3 deferred |
| Acceptance consequence | Preserves the single non-PASS CLI-A criterion; acceptance boundary (H4 §6): if it affects output correctness, governance refusal, type preservation, CLI compatibility or exit-code integrity, it must return for an additional Authority decision before final WS-3 closure — the recorded classification (no such defect) preserves that boundary |
| Reconsideration trigger | Final WS-3 preservation act (R4); any formatter-surface approval (R1/R2); CLI successor commissioning |
| Closure criteria | R1–R4 individually dispositioned under the owning commission |
| Required Authority action | R4 disposition is due at the final WS-3 preservation act |
| Fugue reference | **NO dedicated Fugue row found** (CL-D6 §F1) |

### A7. RC-FCP-1B — Named-subset relaxed joins (register R-08; parent R-19)

| Field | Entry |
|---|---|
| Identifier | RC-FCP-1B (split of RC-FCP-1, L-4) |
| Origin | Fixture-corpus limitations resolution (L-4), split disposition 2026-12-14 |
| Current status | OPEN, DEFERRED with scope evidence recorded (no expected-participant-set contract; D3 §4 binding) |
| Owner | Chorais language evolution (FCQR Stream G) |
| Destination | Chorais language evolution (consider alongside RC-WS4-1) |
| Priority | Low |
| Evidence | RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01; bound to C-7b |
| Acceptance consequence | None blocking WS-3 closure |
| Reconsideration trigger | Any participant-scope or named-subset semantics proposal; WS-5 dependency review |
| Closure criteria | Named-subset relaxed joins designed and accepted under a language commission |
| Required Authority action | None now |
| Fugue reference | FCQR Stream G row RC-FCP-1 (split disposition recorded in the row — recorded by reference; no duplicate row required) |

### A8. C-7b — Expected-participant-set contract (register R-09)

| Field | Entry |
|---|---|
| Identifier | C-7b |
| Origin | C-7a aggregate-strategy corrective commission (D7 §5 / D16) |
| Current status | OPEN (unaffected by C-7a closure) |
| Owner | FCQR Stream G → coordination-contract evolution |
| Destination | FCQR Stream G → coordination-contract evolution |
| Priority | Not recorded (no High tag, unlike C-8a/C-8b) |
| Evidence | D7-CONSOLIDATED-FUTURE-CONCERN-LEDGER.md (C-7b entry); C7A closure disposition closure table; Stream G row added by the 2026-12-14 narrow currency correction |
| Acceptance consequence | None blocking WS-3 closure |
| Reconsideration trigger | Any participant-scope or named-subset semantics proposal; WS-5 dependency review |
| Closure criteria | Expected-participant-set contract designed and accepted |
| Required Authority action | None now |
| Fugue reference | FCQR Stream G row C-7b (present and accurate) |

### A9. RC-I11-1 — ECOS-J (register R-01)

| Field | Entry |
|---|---|
| Identifier | RC-I11-1 |
| Origin | WS-1 closure (carried forward); reaffirmed 2026-12-14 (WORKSTREAM-SEQUENCING-REALIGNMENT-01 "RC-I11-1 → ECOS-J") |
| Current status | OPEN, DEFERRED TO ECOS-J |
| Owner | ECOS-J, Plugin Formalisation |
| Destination | ECOS-J |
| Priority | As recorded in R-01 |
| Evidence | WS-1 closure §5/§8; sequencing reaffirmation |
| Acceptance consequence | None blocking WS-3 closure |
| Reconsideration trigger | ECOS-J commissioning |
| Closure criteria | Concern resolved under ECOS-J |
| Required Authority action | None now |
| Fugue reference | Routing preserved (FCQR-CURRENT-STATE addenda "RC-I11-1 and RC-P4-1 routing unchanged"; ECOS-J documentation record §60 references the routing) but **no dedicated Fugue row found** (CL-D6 §F1) |

### A10. RC-P4-1 — ECOS-J (register R-02)

| Field | Entry |
|---|---|
| Identifier | RC-P4-1 |
| Origin | WS-1 closure (carried forward); reaffirmed 2026-12-14 ("RC-P4-1 → ECOS-J") |
| Current status | OPEN, DEFERRED TO ECOS-J |
| Owner | ECOS-J, Plugin Formalisation |
| Destination | ECOS-J |
| Priority | As recorded in R-02 |
| Evidence | WS-1 closure §5/§8; sequencing reaffirmation |
| Acceptance consequence | None blocking WS-3 closure |
| Reconsideration trigger | ECOS-J commissioning |
| Closure criteria | Concern resolved under ECOS-J |
| Required Authority action | None now |
| Fugue reference | Routing preserved but **no dedicated Fugue row found** (CL-D6 §F1; register already records "NONE FOUND (same absence as RC-I11-1)") |

### A11. Sutarti CLI alignment — RC-SUTARTI-1 (register R-25)

| Field | Entry |
|---|---|
| Identifier | RC-SUTARTI-1 |
| Origin | CLI ratification Q6 (DEFER WITH EXPLICIT OWNERSHIP) |
| Current status | OPEN, DEFERRED |
| Owner | Remote execution / CLI successor commission |
| Destination | Remote execution/CLI successor |
| Priority | Low–Medium |
| Evidence | Five-point preserved scope: remote composition-status propagation, genuine YAML output, explicit format failures, output-option consistency, exit-code correctness; wider formatter classification (H4-D5) retains Sutarti-adjacent formatters in the excluded/uncatalogued population |
| Acceptance consequence | None blocking WS-3 closure; `sutarti exec` remains outside CLI alignment |
| Reconsideration trigger | Remote-execution or CLI successor commissioning |
| Closure criteria | Five-point scope implemented and accepted under the destination commission |
| Required Authority action | None now |
| Fugue reference | **NO dedicated Fugue row found** (root register mentions only the Sutarti transport path, L416) (CL-D6 §F1) |

### A12. ECOS-J developer documentation (register R-20)

| Field | Entry |
|---|---|
| Identifier | ECOS-J-DEVELOPER-DOCUMENTATION-01 |
| Origin | Documentation-matrix commissions (DOC-MATRIX lineage) |
| Current status | ESSENTIAL · OPEN · DEFERRED TO ECOS-J COMMISSIONING |
| Owner | ECOS-J, Plugin Formalisation (ECOS-J remains the future documentation owner) |
| Destination | ECOS-J |
| Priority | ESSENTIAL (at ECOS-J) |
| Evidence | Recorded BY REFERENCE to the authoritative Fugue entry `.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md`; docs-examples skill unimplemented; no complete tutorial generation authorised or performed |
| Acceptance consequence | None blocking WS-3 closure; CL-D7 confirms current matrices are current and additive |
| Reconsideration trigger | ECOS-J commissioning; any MVP workstream acceptance materially changing developer-facing capabilities; earlier Authority direction |
| Closure criteria | Developer documentation (examples, tutorials, walkthroughs) generated and accepted under ECOS-J |
| Required Authority action | None now |
| Fugue reference | `.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md` (dedicated record present — ownership preserved) |

## B. Additional concerns discovered in the authoritative records (commission §5)

### B1. C-8b — Participant-result accessibility: FCQR currency (register R-11)

| Field | Entry |
|---|---|
| Identifier | C-8b (WS-3 obligation WS3-C8B-01..10) |
| Origin | RC-FCP-1 Aggregate-Strategy Commission D8; WS-3 commissioning baseline |
| Current status | **Obligation IMPLEMENTED AND ACCEPTED within WS3-B scope; FCQR Stream G row NOT yet currency-corrected** (row still presents C-8b as a WS-3 obligation, OPEN). The FCQR convention is that underlying records govern |
| Owner | CHORAIS-MVP-ER-01 / WS-3 (row destination) → currency correction required |
| Destination | Currency correction in FCQR Stream G; underlying record governs |
| Priority | Bookkeeping (no semantic change) |
| Evidence | WS3-B accepted; CL-D1 WS3-B classification SATISFIED WITH QUALIFICATIONS |
| Acceptance consequence | None — C-8a's precedent (2026-12-14) shows closure is recorded via Authority act with the row retained as a catalogue position |
| Reconsideration trigger | FCQR currency review |
| Closure criteria | Authority-directed currency correction records WS3-B implementation in the disposition log |
| Required Authority action | **Authority-directed FCQR currency correction recommended (CL-D6 §F2) — NOT executed by the Executor** |
| Fugue reference | FCQR Stream G row C-8b |

### B2. RC-WS3A-1 row destination currency (register R-12)

Same pattern as B1 at lower materiality: the Stream G RC-WS3A-1 row destination reads "→ WS3-B", but WS3-B has completed and RC-WS3A-1's authoritative destination is the declared-binding language phase. Recorded in A1's Fugue-reference field; correction recommended in CL-D6 §F3. No semantic change; underlying record governs.

### B3. Non-concern inventory notes

- **RC-WS3C-1** — CLOSED by Authority determination (WS3-D Final Acceptance Disposition §4; register R-21 closure addendum). Not carried.
- **RC-WS3A-5** — CLOSED (fixture corpus, 2026-12-14). Not carried.
- **C-8a** — CLOSED within accepted WS3-A scope; its Stream G row remains a closed catalogue position (underlying records govern). Not carried.
- **RC-WS4-1/4/5/6, R-16, R-17, R-18** — WS-4/other lineage, outside the WS-3 concern set; preserved untouched in their owning registers and FCQR Stream G.

## Totals

12 mandatory concerns + 2 currency observations; 0 closed, 0 merged, 0 silently reassigned. All open concerns are routed (CL-12 basis).
