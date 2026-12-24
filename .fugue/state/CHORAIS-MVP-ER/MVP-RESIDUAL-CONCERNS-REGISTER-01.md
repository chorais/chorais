# D2 — MVP-RESIDUAL-CONCERNS-REGISTER-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed · **Register point-in-time:** 2026-12-14
**Classification:** MVP programme-level residual-concern view; NOT a new future-concern authority; FCQR remains authoritative

**Recorded copy:** `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (location validated against Fugue conventions: the state directory holds the programme's authoritative state records — `active-tranche.md`, `programme-open-record.md`, `tranche-map.md`). Updates to this register are **additive and attributable** (RC-AC-10). Status changes occur only through Authority decisions. No future concern is closed, reopened or reassigned by this register (commission §9).

**Field legend:** each entry records the 13 mandatory fields of commission §3.

---

## R-01 · RC-I11-1

| Field | Record |
|---|---|
| Identifier | RC-I11-1 |
| Title | Admitted Plugin Identity Collision — the provider registration mechanism permits two admitted entry points with the same name to overwrite one another through last-wins behaviour |
| Origin | WS-1 I-11 loader acceptance (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01` §4, 2026-12-12), acknowledging finding DG-I11-1 |
| Current status | OPEN, deferred (awaiting ECOS-J scheduling) |
| Realisation level | None recorded for the concern; one of two System Probe R5 qualifications (WS-1 closure §4) |
| Owner | CHORAIS-MVP-ER-01 (carried from closed WS-1) |
| Destination | ECOS-J Plugin Formalisation, or a separately authorised corrective commission |
| Priority | Not recorded |
| Dependency | "ECOS-J scheduling" (C7A D7 reconsideration trigger); obligations: System Probe uses collision-free identities; registry precedence contracts preserved |
| Acceptance criteria | Explicit collision refusal determined as preferred future behaviour (§4.2); measurable criteria to be fixed by the successor commission |
| Closure authority | Authority act (collision handling not authorised under I-11 scope) |
| Fugue reference | NONE FOUND (no FCQR row; no `.fugue/future/` record; FCQR-CURRENT-STATE addenda note only "routing unchanged") |
| Last determination | WS-1 closure §5/§8 (2026-12-12/13) "CARRIED FORWARD"; reaffirmed 2026-12-14 (WORKSTREAM-SEQUENCING-REALIGNMENT-01 "RC-I11-1 → ECOS-J") |

## R-02 · RC-P4-1

| Field | Record |
|---|---|
| Identifier | RC-P4-1 |
| Title | Admission-refusal reason not carried into the canonical Chord-visible error (carries RC-I11-2-Q1: admission-level refusal reasons, including version mismatch, not always surfaced) |
| Origin | WS-1 Phase 4 acceptance (`WS1-PHASE4-ACCEPTANCE-DISPOSITION-01` §5.5/§7, 2026-12-12) |
| Current status | OPEN, deferred (awaiting ECOS-J scheduling or a narrowly commissioned bridge-diagnostic correction) |
| Realisation level | None for the concern; second System Probe R5 qualification |
| Owner | CHORAIS-MVP-ER-01 (carried from closed WS-1) |
| Destination | ECOS-J Plugin Formalisation or a separately authorised bridge-diagnostic activity |
| Priority | Not recorded |
| Dependency | Fail-closed admission behaviour remains valid and accepted; no change to the bridge's empty-provider behaviour authorised |
| Acceptance criteria | Diagnostic attribution fidelity framing only; measurable criteria to be fixed by the successor commission |
| Closure authority | Authority act via a separately authorised implementation activity |
| Fugue reference | NONE FOUND (same absence as RC-I11-1) |
| Last determination | WS-1 closure §5/§8 (2026-12-12/13); reaffirmed 2026-12-14 ("RC-P4-1 → ECOS-J") |

## R-03 · RC-WS4-1

| Field | Record |
|---|---|
| Identifier | RC-WS4-1 |
| Title | Deterministic qualifier authoring — `> deterministic` cannot be combined with `> parallel` on one stage; deterministic join evidence is default-produced, not authored |
| Origin | WS-4 acceptance (`WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01` §4 AI-7 / §5, 2026-12-13); underlying record `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` |
| Current status | OPEN, DEFERRED (FCQR Stream G row, by-reference) |
| Realisation level | DESIGN-REALISED for default deterministic evidence; CONTRACT-REALISED for authored determinism (unreachable through existing grammar) |
| Owner | CHORAIS-MVP-ER-01 (inherited; FCQR Stream G) |
| Destination | Chorais language/contract evolution, with ECOS-J consultation where plugin/execution-contract formalisation is affected |
| Priority | Low (FCQR Stream G) |
| Dependency | Chord grammar/AST/EffectiveIR frozen; D3 Join Semantics Contract; grammar changes require separate Authority authorisation |
| Acceptance criteria | Authored `deterministic` qualifier survives parse → AST → EffectiveIR → materialisation and materially alters or asserts runtime join behaviour, with STG-01..07-class evidence |
| Closure authority | Authority determination |
| Fugue reference | FCQR Stream G row RC-WS4-1 (`.fugue/future/fcqr/INDEX.md`, by-reference to the WS-4 register) |
| Last determination | WS4 acceptance §5 (2026-12-13); RC-WS4-6 acceptance §10 (2026-12-14): "RC-WS4-1 remains deferred" |

## R-04 · RC-WS4-4

| Field | Record |
|---|---|
| Identifier | RC-WS4-4 |
| Title | Concurrency entry-point parity — WS-4 concurrency is R4 RUNTIME-REALISED; equivalent execution through the five accepted CLI/HTTP entry points is undemonstrated; blocks any R5 concurrency claim |
| Origin | WS-4 acceptance §2 (R4-only scope); `WS4-D7-ACCEPTANCE-TEST-RESULTS-01.md`; acceptance disposition §2/§5 (2026-12-13) |
| Current status | OPEN, DEFERRED WITH ACCEPTANCE GATE (does not invalidate R4) |
| Realisation level | R4 RUNTIME-REALISED with explicit parity limitation; no R5 concurrency claim made |
| Owner | CHORAIS-MVP-ER-01 |
| Destination | CHORAIS-MVP-ER-01, dedicated R5 validation commission following the WS-1 Phase-5 precedent |
| Priority | Medium (FCQR Stream G) |
| Dependency | WS-1 Phase-5 parity precedent; canonical runtime; Sutarti HTTP surface; freeze ledger |
| Acceptance criteria | The five required entry points execute a representative parallel/join composition with equivalent observable coordination semantics, plus regression and freeze-attribution evidence |
| Closure authority | Authority determination |
| Fugue reference | FCQR Stream G row RC-WS4-4 (by-reference) |
| Last determination | WS4-CLOSURE-CONFIRMATION-01 (2026-12-13): "SYSTEM PROBE CONCURRENCY R4 RUNTIME-REALISED"; RC-WS4-4 "gates any R5 concurrency claim" |

## R-05 · RC-WS4-5

| Field | Record |
|---|---|
| Identifier | RC-WS4-5 |
| Title | Concurrent replay golden digests — join-level replay demonstrated via execution evidence; a dedicated concurrent-replay golden-digest preservation population is not established |
| Origin | `WS4-D9-REPLAY-ASSESSMENT-01.md`; WS4 acceptance §2/§5 (2026-12-13) |
| Current status | OPEN, DEFERRED |
| Realisation level | RUNTIME-REALISED for join-level replay evidence; COMPONENT-REALISED for golden-digest preservation of concurrent replay |
| Owner | CHORAIS-MVP-ER-01 (inherited; FCQR Stream G) |
| Destination | Chorais runtime replay/conformance successor activity, consulting the existing RC future-concern lineage rather than reopening it automatically |
| Priority | Low (FCQR Stream G) |
| Dependency | Existing replay/provenance model; XM8 freeze machinery; RC lineage records |
| Acceptance criteria | Stable golden digests over concurrent join replay evidence across repeated execution and entry-point equivalence where applicable |
| Closure authority | Authority determination |
| Fugue reference | FCQR Stream G row RC-WS4-5 (by-reference) |
| Last determination | WS4 acceptance §5 (2026-12-13); unchanged through WS-4 closure instruments |

## R-06 · RC-WS4-6

| Field | Record |
|---|---|
| Identifier | RC-WS4-6 |
| Title | Level-S timeout authoring — Chord could not author a coordination-scope timeout on `> wait`/`> aggregate` (runtime consumption existed; language-authorability gap) |
| Origin | WS-4 corrective phase (Addendum 3; Grammar Blast-Radius Report); formalised by `WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01` §3–§4; narrow language commission `RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01` executed |
| Current status | OPEN — implementation ACCEPTED; authorised narrow five-surface XM8 re-freeze executed and fully green (manifest `c29c6aeb…`, membership 397); final closure Authority-reserved ("commissioning is NOT concern closure") |
| Realisation level | R4 RUNTIME-REALISED, subject to preservation completion (now complete) and the evidence-supported scope; R5 not determined |
| Owner | CHORAIS-MVP-ER-01 / RC-WS4-6 language commission; FCQR Stream G |
| Destination | Chorais language evolution (PRIORITISED candidate; realised through the executed language commission) |
| Priority | High (PRIORITISED) |
| Dependency | Chord grammar/parser/AST/EffectiveIR (five-surface re-freeze executed); D3 §7 timeout contract; RC-WS4-3 runtime-consumption baseline |
| Acceptance criteria | `TimeoutClause` carriage on wait/aggregate qualifiers with source-to-runtime evidence and no regression to Level-I timeout behaviour; closure eligibility = re-freeze green + language conformance green + tree-sitter alignment green + digests recorded + FCQR Stream G updated by reference |
| Closure authority | Final closure reserved to the Authority (`RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01` D-7/D-10) |
| Fugue reference | FCQR Stream G row RC-WS4-6 (by-reference) + dated FCQR addenda (implementation acceptance; re-freeze green, 2026-12-14) |
| Last determination | `RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01` D-7 "remains OPEN PENDING PRESERVATION"; preservation since executed green (2026-12-14) |

## R-07 · RC-FCP-1A

| Field | Record |
|---|---|
| Identifier | RC-FCP-1A |
| Title | Aggregate strategy authorability — `strategy ALL/first/any/quorum_n` authoring on `> aggregate` (Level-S strategy qualifier authoring) |
| Origin | Limitation L-4 of the Chord Fixture Corpus Preservation Commission (`CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01` §7, Work Unit D); consumed by `RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01` (D1–D16) |
| Current status | TECHNICAL IMPLEMENTATION ACCEPTED, PRESERVATION CARRIED; final closure recording to be reconciled with the consolidated post-WS-3 preservation event |
| Realisation level | R4 RUNTIME-REALISED WITH RECORDED LIMITATIONS |
| Owner | CHORAIS-MVP-ER-01 aggregate-strategy commission |
| Destination | Aggregate-strategy preservation/acceptance (consolidated post-WS-3 XM8 re-freeze) |
| Priority | Low (inherited from RC-FCP-1) |
| Dependency | XM8 consolidated re-freeze DEFERRED UNTIL WS-3 COMPLETION; interim drift ledger rows 1–4 |
| Acceptance criteria | Authority acceptance of the D1–D16 package (granted); re-freeze executed as a separate Authority act with fully green lockdown |
| Closure authority | Authority act — closure recording "SHALL be reconciled with the consolidated post-WS-3 preservation event" (`WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8.1) |
| Fugue reference | FCQR Stream G row `RC-FCP-1` (split disposition recorded in the row); underlying record `RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md` |
| Last determination | `WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8.1/§12 (2026-12-14) |

## R-08 · RC-FCP-1B

| Field | Record |
|---|---|
| Identifier | RC-FCP-1B |
| Title | Named-subset relaxed joins — validated named-subset relaxed join semantics for Level-S joins |
| Origin | L-4 split (`RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01` D13/D7 scope evidence) |
| Current status | OPEN, DEFERRED ("REMAINS OPEN, DEFERRED"; explicitly NOT implementation-eligible: composition equivalence ≠ named-subset validation) |
| Realisation level | None recorded |
| Owner | CHORAIS-MVP-ER-01; FCQR Stream G catalogue position |
| Destination | FCQR Stream G / coordination-contract evolution |
| Priority | Low (parent RC-FCP-1) |
| Dependency | C-7b (expected-participant-set contract is precisely the gap 1B would need closed); any proposal must separately address participant-identity validation, required-set semantics, ambient-scope membership and the D3 §4 ambiguity rule |
| Acceptance criteria | Accepted participant-scope contract and tests; no new named-scope syntax without authority |
| Closure authority | Authority act (Executor prohibited from closing it) |
| Fugue reference | FCQR Stream G row `RC-FCP-1` (by-reference) |
| Last determination | `WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8.2/§12 (2026-12-14) |

## R-09 · C-7b

| Field | Record |
|---|---|
| Identifier | C-7b |
| Title | No expected-participant-set contract — an ambient deferred participant is attributed in evidence but cannot be validated against an authored expectation; no such contract exists in the language/runtime |
| Origin | RC-FCP-1A commission D7 §5 / D16 ("observable but not enforced"); consolidated in `C7A D7-CONSOLIDATED-FUTURE-CONCERN-LEDGER.md` (2026-12-14) |
| Current status | **CLOSED (2026-12-16)** — see "Register addendum — WS5-B closure review: C-7b closure and R-17 split obligations (additive, 2026-12-16)" |
| Realisation level | Not applicable (deferred language capability, not implemented) |
| Owner | FCQR Stream G (catalogue position); coordination-contract evolution |
| Destination | FCQR Stream G → coordination-contract evolution |
| Priority | Not recorded (no High tag, unlike C-8a/C-8b) |
| Dependency | Bound to RC-FCP-1B; reconsideration trigger: any participant-scope or named-subset semantics proposal; WS-5 dependency review |
| Acceptance criteria | Accepted participant-scope contract and tests; no new named-scope syntax without authority |
| Closure authority | Authority act (participant-scope semantics decision); "closing 1A must not be read as resolving them" (D13) |
| Fugue reference | NO dedicated FCQR Stream G row (see D5 duplicate/conflict note: routing says Stream G, row absent — Disposition-Log mentions only) |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-ACCEPTANCE-AND-CONCERN-DISPOSITION-01 §2 (2026-12-16): "C-7b: CLOSE, SUBJECT TO FCQR RECORDING" — C7B-01..07 satisfied by the accepted participant-scope contract; scope qualification preserved: "the decision applies to the accepted participant-scope contract, not every conceivable future coordination model". Prior: `C7A-CLOSURE-DISPOSITION-01` table (2026-12-14) |

## R-10 · C-8a

| Field | Record |
|---|---|
| Identifier | C-8a |
| Title | Unresolved interpolation — an authored `${name}`-class reference that resolves against nothing was carried into the runtime as literal text with no diagnostic (WS-1 finding 2a inherited; AB-09 pin) |
| Origin | WS-1 finding 2a; recorded in RC-FCP-1A commission D8/D16; routed to WS-3 by `C7A-NAMED-AGGREGATE-CORRECTION-01` §6.1 (routing record `D5-C8A-WS3-ROUTING-RECORD.md`); FCQR Stream G row added |
| Current status | IMPLEMENTATION ACCEPTED, FINAL CLOSURE CONDITIONAL — the §4 fixture condition (RC-WS3A-5) was executed and satisfied 2026-12-14; final closure remains Authority-reserved |
| Realisation level | Actual runtime reference consumption established within the authorised WS3-A scope (acceptance disposition §2); not stated as an R-level |
| Owner | CHORAIS-MVP-ER-01 / WS3-A |
| Destination | WS3-A, conditional closure |
| Priority | High (REQUIRED FOR WS-3) (FCQR Stream G row) |
| Dependency | RC-WS3A-5 fixture gate — SATISFIED; "C-8a acceptance evidence remains green" is a WS3-A completion condition |
| Acceptance criteria | Accepted superset C8A-01..10 + SP-A1..A4 + GOV1-01..10 (31 WS3-A conformance tests passing); intentional literal-string behaviour remains available |
| Closure authority | Authority act (Executor SHALL NOT independently close C-8a) |
| Fugue reference | FCQR Stream G row `C-8a` (by-reference to the C7A routing record) |
| Last determination | `WS3-A-ACCEPTANCE-DISPOSITION-01` §3/§9 (2026-12-14); fixture condition satisfied same day |

## R-11 · C-8b

| Field | Record |
|---|---|
| Identifier | C-8b |
| Title | Participant-result accessibility — deferred and merged participant results land in `RuntimeState.accumulated_outputs` under `stage:<id>` keys but no Chord authoring surface can reference them from an aggregate body (AB-02 pin) |
| Origin | RC-FCP-1A commission D8/D10/D16; routed by `C7A-NAMED-AGGREGATE-CORRECTION-01` §6.2 (routing record `D6-C8B-WS3-ROUTING-RECORD.md`); FCQR Stream G row added |
| Current status | OPEN; owned by WS3-B (mandatory); WS3-B commission recorded DRAFT FOR ISSUE — NOT EFFECTIVE, no implementation authority |
| Realisation level | Runtime retention evidenced (AB-02); authoring surface unrealised |
| Owner | CHORAIS-MVP-ER-01 / WS3-B |
| Destination | WS3-B |
| Priority | High (REQUIRED FOR WS-3) (FCQR Stream G row) |
| Dependency | WS3-A accepted binding contract (no second resolver or value-identity model); RC-WS3A-1 folded into WS3-B scope; MVP register consumption (WS3-B0) |
| Acceptance criteria | C8B-01..12 + SP-B1..B5 + NB-01..10; gates WS3-B0..B8; Executor SHALL NOT self-close C-8b or WS3-B |
| Closure authority | Authority act after WS3-B evidence |
| Fugue reference | FCQR Stream G row `C-8b` (by-reference to the C7A routing record) |
| Last determination | WS3-B commission recorded DRAFT FOR ISSUE (2026-12-14); WS3-A acceptance §8 sequencing |

## R-12 · RC-WS3A-1

| Field | Record |
|---|---|
| Identifier | RC-WS3A-1 |
| Title | Stage identity ergonomics — the author-facing `stages.` root exposes plan identifiers such as `stage_X`; a stable, understandable mapping between Chord-authored stage identity and runtime result identity is required |
| Origin | WS3-A commission deliverable `WS3-A-D11-RESIDUAL-CONCERNS-AND-SUCCESSOR-DEPENDENCIES-01.md` (deferred per AD-1 R3/R5) |
| Current status | OPEN, routed to WS3-B |
| Realisation level | Not recorded |
| Owner | WS3-A (carried); destination owner WS3-B |
| Destination | WS3-B, with subsequent declared-binding ergonomics considered separately |
| Priority | Not separately recorded |
| Dependency | WS3-B §5.3 (identity mapping, no silent fallback to arbitrary plan IDs); gate WS3-B5 |
| Acceptance criteria | A stable, understandable mapping between Chord-authored stage identity and runtime result identity |
| Closure authority | Authority act at WS3-B acceptance |
| Fugue reference | NONE FOUND (WS3-A-internal concern) |
| Last determination | `WS3-A-ACCEPTANCE-DISPOSITION-01` §5/§9 (2026-12-14) |

## R-13 · RC-WS3A-2

| Field | Record |
|---|---|
| Identifier | RC-WS3A-2 |
| Title | Binding-root permission authoring — the runtime governance mechanism for `binding_root_permissions` exists and is enforced, but no authored Chord syntax/authoring contract exists for it |
| Origin | WS3-A D11; reaffirmed by the FA-07 governance disclosure in `WS3-A-FIXTURE-COMPLETION-REPORT-01.md` §6 |
| Current status | OPEN, routed to MVP-GOV1-01 |
| Realisation level | Runtime enforcement implemented and accepted (GOV1 matrix); authoring syntax is the gap; no R-level assigned |
| Owner | WS3-A (carried); destination owner MVP-GOV1-01 (CHORAIS-MVP-ER-01 governance ownership) |
| Destination | MVP-GOV1-01 |
| Priority | Not separately recorded |
| Dependency | MVP-GOV1-01 conditions GC1–GC8; FA-07 exercises permissions via the existing `metadata["governance"]` channel only |
| Acceptance criteria | An accepted authoring and enforcement contract without creating a competing governance mechanism |
| Closure authority | Authority act (language-surface decision per WS3-A D11) |
| Fugue reference | NONE FOUND |
| Last determination | `WS3-A-ACCEPTANCE-DISPOSITION-01` §5/§9 (2026-12-14) |

## R-14 · RC-WS3A-5

| Field | Record |
|---|---|
| Identifier | RC-WS3A-5 |
| Title | Missing Chord fixtures — the canonical Chord fixture corpus required by the WS3-A acceptance disposition §4 was absent from WS3-A's deliverables |
| Origin | WS3-A D9/D11 disclosure; converted to a mandatory corrective gate by `WS3-A-ACCEPTANCE-DISPOSITION-01` §4 |
| Current status | EXECUTED AND SATISFIED; CLOSURE-ELIGIBLE; closure Authority-reserved (acceptance disposition §7) |
| Realisation level | Not applicable (documentation/corpus gate) |
| Owner | WS3-A (Executor Zed) |
| Destination | WS3-A fixture completion |
| Priority | Immediate corrective gate (disposition §9: "IMMEDIATE FIXTURE GATE") — now discharged |
| Dependency | None remaining; was also a condition for C-8a final closure and WS3-B0 |
| Acceptance criteria | FA-01..FA-08 fixtures; FA-AC-01..10; mandatory sanity commands + equivalence; fixture-completion report — ALL SATISFIED (8 fixtures under `tests/fixtures/runtime/ws3a/`; sanity 114/114 both invocations; regression 10,307/12/0; XM8 gate-3 record; manifest unchanged) |
| Closure authority | Authority act reserved by acceptance disposition §7 |
| Fugue reference | NONE FOUND (WS3-A-internal concern) |
| Last determination | `WS3-A-FIXTURE-COMPLETION-REPORT-01.md` §7 + active-tranche (2026-12-14) |

## R-15 · MVP-GOV1-01

| Field | Record |
|---|---|
| Identifier | MVP-GOV1-01 (identifier clarification GOV-1 → MVP-GOV1-01, 2026-12-14; NOT the historical GOV programme lineage in `.fugue/future/gov/`) |
| Title | Binding-Level Governance and Admission — governance of runtime value resolution; authorisation of binding access; prevention of restricted-value leakage; provenance and attribution; governance enforcement before values reach consumers |
| Origin | AD-12 / §10.3 GOV-1 gate of `WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01`; adjudicated by `MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01` (2026-12-14) |
| Current status | OPEN — enforcement locus ADJUDICATED (APPROVE WITH CONDITIONS: GC1–GC8 + GOV1-01..10); GOV1 evidence recorded in the accepted WS3-A suite; concern closes only on accepted GOV1 evidence (Authority-reserved) |
| Realisation level | Not applicable (governance concern) |
| Owner | CHORAIS-MVP-ER-01 (not the historical GOV programme); initial workstream WS-3; approved enforcement host `stage_executor.py` `_resolve_binding`/`_effective_governance_metadata` |
| Destination | MVP binding-level governance |
| Priority | Mandatory gate (AD-12) |
| Dependency | GC1–GC8 conditions; GOV1-01..10 acceptance tests (all passing in the accepted WS3-A suite); incoming concern RC-WS3A-2 (authoring contract) |
| Acceptance criteria | GOV1-01..10 (authorised input resolves; prohibited source refused; reserved keys inaccessible; refusal prevents dependent execution; memory preflight preserved; tool governance preserved; refusal provenance attributable; missing authority fails closed; no competing mechanism; regressions green) |
| Closure authority | Authority act — "concern closes only on accepted GOV1 evidence" (identifier-mapping record) |
| Fugue reference | NONE FOUND in `.fugue/future/` (deliberately excluded from the historical `gov/` lineage by the designation instrument) |
| Last determination | Locus determination (2026-12-14): "APPROVE THE CANONICAL RESOLUTION LOCUS WITH THE TEN ACCEPTANCE TESTS"; pre-issue safeguard VERIFIED PASSED; WS3-A acceptance routed RC-WS3A-2 in |

## R-16 · Aggregate-body invocation (boundary assessment)

| Field | Record |
|---|---|
| Identifier | No formal ID — recorded as "Aggregate-body invocation" in C7A D7, C7A-CLOSURE §6, WS3-TRANSITION §8.3, MVP register §4 |
| Title | Tool invocation rows inside `> aggregate` bodies are unexecuted (`runtime.stage.invocations_unexecuted`); the boundary question of operationalising them (Alternative 1) versus the canonical aggregate → join result → subsequent tool stage pattern (Alternative 2) |
| Origin | RC-FCP-1A D16 residual 7; carried through C7A D6 §6/D7 and WS3-TRANSITION §8.3 |
| Current status | Concern OPEN; boundary design question DETERMINED — AD-6 ratified ALTERNATIVE 2; WS3-B B-4 adopts it ("existing explicit refusal of unsupported aggregate-body invocations remains binding") |
| Realisation level | Refusal behaviour runtime-realised; invocation capability deliberately unimplemented (ratified exclusion) |
| Owner | Chorais runtime execution; WS-3 dependency review → WS3-B boundary assessment |
| Destination | WS3-B boundary assessment |
| Priority | Not recorded |
| Dependency | C-8b/WS3-B; NB-09 negative test preserves the refusal |
| Acceptance criteria | Canonical post-join tool execution demonstrated (Alternative-2 pathway via join-result binding) |
| Closure authority | Authority act; substantively resolved by AD-6 pending WS3-B realisation and acceptance |
| Fugue reference | NONE FOUND |
| Last determination | Design ratification AD-6 (2026-12-14); WS3-B commission B-4 (recorded same day) |

## R-17 · Level-S participant work

| Field | Record |
|---|---|
| Identifier | No formal ID — "Level-S participant work" (MVP register §4; C7A D7 ledger); "Level-S participant-work boundary" (D16 residual 6) |
| Title | Tool rows inside a `> parallel` stage body become a Level-B `parallel_invocations` block — deferred Level-S participants cannot carry tool work under existing `_extract_parallel_qualifier` behaviour; real-subprocess timing proven at Level-I only |
| Origin | RC-FCP-1A D16 residual 6; D9 evidence-scope disposition; C7A D7 ledger; C7A-CLOSURE §6 |
| Current status | OPEN — **SPLIT OBLIGATIONS (2026-12-16)**: persona-participation component SATISFIED by accepted WS5-B evidence; original Level-S tool-work obligation OUTSTANDING — see "Register addendum — WS5-B closure review: C-7b closure and R-17 split obligations (additive, 2026-12-16)". Reinforced by the WS5-B final closure confirmation (§7/D-6, 2026-12-16): WS5-B acceptance SHALL NOT imply R-17 closure |
| Realisation level | Not recorded as an R-level (capability boundary: Level-I form proven; Level-S tool work unrealised). WS5-B update (2026-12-16): Level-S parallel **persona** participation now realised (R4) and accepted; the Level-S **tool-work** boundary of the Title remains unrealised |
| Owner | CHORAIS-MVP-ER-01 |
| Destination | WS-5 dependency review (MVP register §4); "Future runtime/language assessment" (C7A-CLOSURE §6) |
| Priority | Not recorded |
| Dependency | WS-5 commissioning decision (WS-5 NOT OPENED; WS3-SEQUENCING-REALIGNMENT orders WS-3 → WS-5 with WS-5 consuming the accepted WS-3 result-binding contract); WS-3 commissioning reconsideration trigger |
| Acceptance criteria | Authorised execution contract and end-to-end evidence |
| Closure authority | Authority determination |
| Fugue reference | NONE FOUND |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-WS5B-FINAL-CLOSURE-CONFIRMATION-01 §7/D-6 (2026-12-16): "R-17 remains OPEN, with original Level-S tool-work obligations preserved" — WS5-B ACCEPTED AND CLOSED WITH CARRIED CONCERNS; the persona-participation component is satisfied; the original Level-S tool-work obligation remains OPEN under its existing authoritative ownership, SHALL NOT be absorbed into R-27, SHALL NOT be assigned to WS5-C; a clear successor decision input is preserved; no Level-S tool-work implementation authorised. Prior: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-ACCEPTANCE-AND-CONCERN-DISPOSITION-01 §2 (2026-12-16): "R-17: RETAIN OPEN WITH SPLIT OBLIGATIONS". Prior: `C7A-CLOSURE-DISPOSITION-01` §6 (2026-12-14); MVP register §4 destination |

## R-18 · Tree-sitter aggregate strategy

| Field | Record |
|---|---|
| Identifier | No formal ID — "Tree-sitter alignment / Tree-sitter aggregate strategy / Tree-sitter-chord aggregate-strategy alignment" |
| Title | Tree-sitter-chord grammar not mirrored — the aggregate-strategy amendment is implemented in the Chorais generator/EBNF/parser only; the tree-sitter-chord repository lacks the aggregate strategy clause (the RC-WS4-6 timeout alignment mirrored only `timeout_clause`; a `strategy` form still parses as ERROR) |
| Origin | RC-FCP-1A D16 residual 1; carried through the C7A corrective commission D7 ledger and `C7A-CLOSURE-DISPOSITION-01` §6 |
| Current status | OPEN |
| Realisation level | Not recorded (editor-layer alignment concern; no R-level claim) |
| Owner | CHORAIS-MVP-ER-01 (inherited residual) |
| Destination | Chord editor tooling (tree-sitter-chord alignment commission) |
| Priority | Not recorded |
| Dependency | Editor-tooling commissioning (reconsideration trigger); parent commission granted "no tree-sitter authority" |
| Acceptance criteria | Grammar and corpus parity demonstrated |
| Closure authority | Authority determination; requires a separate alignment commission |
| Fugue reference | NONE FOUND |
| Last determination | `C7A-CLOSURE-DISPOSITION-01` §6 (2026-12-14); RC-WS4-6 D7 tree-sitter report confirms the gap persists |

## R-19 · L-4 / RC-FCP-1 (parent, split)

| Field | Record |
|---|---|
| Identifier | RC-FCP-1 (alias L-4, Fixture Corpus Limitation 4) |
| Title | Level-S strategy authorability — FIRST/ANY/QUORUM join strategies are runtime-realised (WS-4, R4) and authorable at Level-I, but Chord cannot author a strategy qualifier on `> wait`/`> aggregate` |
| Origin | Chord Fixture Corpus Preservation Commission limitation L-4, entered by `CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01` §7 (Work Unit D) |
| Current status | OPEN, split-dispositioned — RC-FCP-1A consumed (technical implementation accepted, preservation carried; R-07); RC-FCP-1B remains deferred (R-08); parent closure posture (retain RC-FCP-1 open with 1B-only scope, or create a 1B successor) is an explicit Authority decision |
| Realisation level | Runtime strategies R4 RUNTIME-REALISED; language-authorability gap is the concern; "L-4 is NOT declared universally resolved" |
| Owner | CHORAIS-MVP-ER-01 successors; language-evolution stream |
| Destination | Chorais language evolution (FCQR Stream G; consider alongside RC-WS4-1) |
| Priority | Low |
| Dependency | RC-WS4-6 precedent demonstrated the realisation path; RC-WS4-1 shares the qualifier surface |
| Acceptance criteria | Underlying record's required acceptance tests (positive strategy parsing on wait/aggregate; structural survival AST→IR→EffectiveIR→materialisation; runtime conformance; loud negatives; regression + XM8 discipline) |
| Closure authority | Authority act ("Final closure is reserved to Authority") |
| Fugue reference | FCQR Stream G row `RC-FCP-1` → underlying record `RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md` (preserved untouched by the split addendum) |
| Last determination | `WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8 (2026-12-14); FCQR split addendum |

---

## Register summary

| Status | Count | Concerns |
|---|---|---|
| OPEN (deferred / awaiting successor) | 9 | R-01, R-02, R-03, R-05, R-08, R-09, R-12, R-13, R-18 |
| OPEN with implementation accepted / preservation phase | 4 | R-06 (RC-WS4-6), R-07 (RC-FCP-1A), R-10 (C-8a), R-15 (MVP-GOV1-01) |
| OPEN, awaiting successor commission effectiveness | 3 | R-11 (C-8b), R-16 (aggregate-body), R-17 (Level-S) |
| EXECUTED/SATISFIED, closure Authority-reserved | 2 | R-14 (RC-WS3A-5), (R-06 preservation portion) |
| OPEN, split-dispositioned parent | 1 | R-19 (L-4/RC-FCP-1) |

Closed concerns inventoried for traceability only: RC-WS4-2, RC-WS4-3 (CLOSED 2026-12-13; no FCQR rows, deliberately).

End of D2.

---

## Register addendum — Authority decisions of 2026-12-14 (additive)

**Authority instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01 (recorded verbatim in programme history). Status changes recorded below occur **only through these Authority decisions** (register RC-AC-10; commission §6). The R-01..R-19 rows above are preserved unchanged; this addendum is the authoritative status surface for the entries it names.

| Entry | Change | Determination |
|---|---|---|
| R-10 · C-8a | CLOSED | **C-8a: RESOLVED AND CLOSED WITHIN WS3-A SCOPE** (disposition §3.3). Qualification preserved: closure does not establish join-selected result accessibility, interpolator-chain runtime consumption, persistent memory binding, declared-binding syntax or persona-specific value scopes. FCQR Stream G row remains as a closed catalogue position |
| R-14 · RC-WS3A-5 | CLOSED | **RC-WS3A-5: RESOLVED AND CLOSED** (disposition §4.3). The eight FA fixtures under `tests/fixtures/runtime/ws3a/` become part of the continuing Chord language-conformance baseline; subsequent workstreams SHALL preserve their validity |
| WS3-A (stage) | ACCEPTED AND COMPLETE | **WS3-A: ACCEPTED AND COMPLETE WITH CARRIED CONCERNS** (disposition §5); all gates WS3-A0..A10 SATISFIED; no further implementation authority remains active under WS3-A |
| Register | ACCEPTED | **MVP RESIDUAL-CONCERNS REGISTER: ACCEPTED** as a reporting and reconciliation instrument (disposition §7); SHALL NOT supersede Fugue's Future Concerns process, FCQR, existing ownership, closure acts or concern identifiers |
| WS3-B | FORMALLY ISSUED | WS3-B commission **FORMALLY ISSUED**, effective upon formal recording of the disposition, subject to opening gate WS3-B0 (disposition §8) |
| R-09 · C-7b | Currency correction directed | Narrow FCQR currency correction executed per disposition §7.3 — Stream G row added; original routing preserved; record `C7B-FCQR-CURRENCY-CORRECTION-RECORD-01.md`. Status unchanged (OPEN, DEFERRED) |

**Unchanged by this addendum:** R-01..R-09, R-11..R-13, R-15..R-19 keep their recorded statuses (RC-WS3A-1 remains OPEN → WS3-B, disposition D-5; RC-WS3A-2 remains OPEN → MVP-GOV1-01, D-6; XM8 re-freeze remains DEFERRED UNTIL WS-3 COMPLETION, D-10; WS3-C, WS3-D and WS-5 remain UNOPENED, D-12). WS3-B0 determination: **PASS WITH CONDITIONS** (opening record `WS3-B-OPENING-AND-SCOPE-RECORD-01.md`, 2026-12-14).

End of addendum.

---

## Register addendum — WS3-B acceptance (additive, 2026-12-14)

**Authority instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01.md`). Status changes recorded below occur **only through these Authority decisions** (register RC-AC-10; commission §6). The R-01..R-19 rows above and all prior addenda are preserved unchanged; this addendum is the authoritative status surface for the entries it names.

| Entry | Change | Determination |
|---|---|---|
| R-11 · C-8b | CLOSED | **C-8b: RESOLVED AND CLOSED WITHIN WS3-B SCOPE** (disposition §3.4, D-2). Qualification preserved: closure does not establish direct tool execution inside aggregate bodies, new join strategies, new participant-selection semantics, persistent memory integration, new interpolation syntax or persona-specific result bindings (disposition §3.4); those matters retain their existing destinations |
| R-11 · C-8b realisation | R4 RUNTIME-REALISED | **WS3-B join-result binding: R4 RUNTIME-REALISED** (disposition §7, D-3), demonstrated through SP-B1..SP-B5 end-to-end System Probe subprocess evidence; no separate R5 end-user parity determination is made by this disposition |
| R-12 · RC-WS3A-1 | Runtime mapping component RESOLVED; authoring ergonomics DEFERRED | Runtime identity mapping **RESOLVED** (disposition §4.1, D-4): stable stage identification, participant-identity preservation, explicit failure for unmapped identities, no silent substitution of generated plan identifiers. The remaining authoring-ergonomics component (qualified-reference verbosity, stage-renaming sensitivity) is **DEFERRED TO THE DECLARED-BINDING DESIGN PHASE** (disposition §4.2, D-5); the original concern identifier, evidence of the resolved runtime component, the remaining authoring limitation, the proposed successor destination and measurable future acceptance criteria are preserved; no new declared-binding syntax is authorised |
| R-13 · RC-WS3A-2 | Status unchanged | **OPEN, destination MVP-GOV1-01** (disposition §5, D-6): existing binding governance remains authoritative; WS3-B consumes the existing enforcement model; the `binding_root_permissions` authoring contract remains unresolved; no competing governance mechanism or implicit permission syntax is established; the concern remains visible in this register and its future closure requires an accepted authoring and enforcement contract with appropriate negative-path evidence |
| WS3-B (stage) | ACCEPTED AND COMPLETE | **WS3-B: ACCEPTED AND COMPLETE WITH CARRIED CONCERNS** (disposition §13, D-10); D1–D11 ACCEPTED (§2, D-1); all gates WS3-B0..B8 SATISFIED (§12); no mandatory WS3-B acceptance gate remains outstanding; no further implementation activity remains authorised under WS3-B. This disposition does not close WS-3 as a whole (§1) |
| Fixture corpus | 118-fixture baseline ACCEPTED | **118/118 Chord sanity fixtures ACCEPTED** (disposition §8, D-7); every subsequent workstream changing Chord semantics SHALL maintain the accepted fixture corpus; no fixture may be silently excluded, weakened or rewritten to conceal a regression |
| Governance, provenance, replay | SATISFIED | Governance and replay requirements **SATISFIED** (disposition §9, D-8); the existing MVP-GOV1-01 boundary remains binding; no additional trust or governance authority is granted |
| XM8 | Interim preservation accepted | Interim XM8 preservation **SATISFIED WITH CONSOLIDATED RE-FREEZE DEFERRED** (disposition §10, D-9): thirteen authorised pinned-surface discrepancies reconciled by exact path and digest, zero unexplained drift, manifest digest `c29c6aeb…` unchanged, no re-freeze executed; authoritative interim ledger `INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` continues |
| WS3-C | Next proposed stage, NOT OPENED | **WS3-C: Interpolator Consumption and Typed Transformation** recorded as the next proposed WS-3 implementation stage (disposition §14, D-11); it is **NOT OPENED** by this disposition and requires a separate R-17-4 commission; the future commission SHALL consume the accepted WS3-A reference-resolution and WS3-B join-result binding contracts, maintain the fixture corpus and preserve interim XM8 discipline |
| WS3-D / WS-5 | NOT OPENED | WS3-D and WS-5 remain **UNOPENED** (disposition §§14–15, D-12) |

**Successor routing recorded (disposition §11):** C-8b CLOSED (WS3-B); RC-WS3A-1 runtime identity mapping RESOLVED (WS3-B) with authoring ergonomics DEFERRED (declared-binding phase); RC-WS3A-2 OPEN (MVP-GOV1-01); C-8a CLOSED (WS3-A); C-7b OPEN DEFERRED (FCQR Stream G); RC-FCP-1B OPEN DEFERRED (FCQR Stream G); RC-I11-1 OPEN (ECOS-J); RC-P4-1 OPEN (ECOS-J / bridge diagnostics). Reconciliation only — **no existing Fugue future-concern identifier or destination is superseded**.

**Unchanged by this addendum:** R-01..R-10, R-14..R-19 keep their recorded statuses, including RC-I11-1 and RC-P4-1 → ECOS-J, C-7b and RC-FCP-1B → FCQR Stream G, and the aggregate-body (R-16) and Level-S (R-17) boundaries reaffirmed by disposition §§3.4 and 6.3 (single resolver; existing WS-4 coordinator authoritative; parallel participants → join result → subsequent tool stage; `__ws3b_join_results__` remains a reserved internal key). WS3-B acceptance evidence (Executor-reported, accepted §2): C8B-01..12 12/12; SP-B1..B5 5/5; FB-AC-01..10 passing; sanity 118/118; full unit regression 10,351 passed / 12 skipped / 0 failed; XM8 13 individually attributed discrepancies, all reconciled.

End of addendum.

---

## Register addendum — ECOS-J documentation concern (additive, 2026-12-14)

**Authority instrument:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 (+ ADDENDUM DOC-MATRIX-01), recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/`. This addendum is additive recording only; the R-01..R-20 rows above and all prior addenda are preserved unchanged.

| Entry | Recording |
|---|---|
| R-20 · ECOS-J-DEVELOPER-DOCUMENTATION-01 | **ESSENTIAL · OPEN · DEFERRED TO ECOS-J COMMISSIONING · owner ECOS-J, Plugin Formalisation** — Chord and Chorais Developer Documentation, Examples, Tutorials and Walkthroughs. Recorded **by reference** to the authoritative Fugue entry `.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md`; this register references but does not supersede it (parent instrument §12). Reconsideration trigger: ECOS-J commissioning, any MVP workstream acceptance materially changing developer-facing capabilities (DOC-MATRIX-01 §15), or earlier Authority direction. Documentation acceptance requirements: DOC-01..DOC-14 and DM-AC-01..16 |

**Deliverables supporting the concern (planning corpus only):** documentation instruction/planning corpus D1–D10 and three additive designator matrices `docs/examples-matrix.md` / `docs/walkthrough-matrix.md` / `docs/tutorials-matrix.md` — 50 designators, 43 READY-FOR-GENERATION / 7 EVIDENCE-PENDING. The matrices are catalogues and generation instructions for a **future docs-examples skill that does not exist**; no documentation production, no skill implementation and no ECOS-J opening are authorised or claimed.

**Commission §11 cross-programme deferred-concern reconciliation performed** (D8): 17 deferred MVP concerns reconciled against `.fugue/future/` — 9 mismatches flagged to the Authority for disposition (including RC-I11-1/RC-P4-1 routed to ECOS-J but recorded nowhere in `.fugue/future/`; R-16 successor locus; R-18 owner; RC-FCP-1B FCQR row). **No concern is closed, reopened, reassigned or re-prioritised by this addendum**; Fugue's authoritative future-concern process retains exclusive authority over those acts, and RC-I11-1/RC-P4-1 retain their plugin-formalisation routing (complementary to this documentation concern, not merged).

End of addendum.

---

## Register addendum — WS3-C acceptance and residual disposition (additive, 2026-12-14)

**Authority instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01.md`). Status changes recorded below occur **only through these Authority decisions** (register RC-AC-10; WS3-C register commission §6). The R-01..R-20 rows above and all prior addenda are preserved unchanged; this addendum is the authoritative status surface for the entries it names.

### New entries R-21..R-23 (WS3-C residual concerns, first recorded here)

## R-21 · RC-WS3C-1

| Field | Record |
|---|---|
| Identifier | RC-WS3C-1 |
| Title | Deferred interpolator vocabulary — `default` and `exists` filters are declared but not runtime-consumed through the WS3-C transformation pathway; unsupported use fails explicitly (no silent fallback) |
| Origin | WS3-C0 opening record §3.4; disclosed in `WS3-C-D11-RESIDUAL-CONCERNS-01.md` |
| Current status | OPEN, REQUIRED WS3-D DEPENDENCY (disposition §3) |
| Realisation level | Not realised (explicit failure only); R-level to be established by WS3-D |
| Owner | WS3-C (carried); destination owner WS3-D |
| Destination | WS3-D — AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-AND-PERSISTENCE-REALISATION-01 (directed, NOT OPENED) |
| Priority | Mandatory WS3-D requirement; blocks WS3-D acceptance (routing matrix §6) |
| Dependency | WS3-D SHALL determine and implement accepted semantics for: missing vs null values, empty vs absent values, `default` fallback eligibility, `exists` boolean results, type preservation, filter chaining, memory-root consumption, governance refusal, provenance and replay (disposition §3). **Binding safety rule: a governance refusal SHALL NOT be converted into a successful default value** |
| Acceptance criteria | Both filters execute through the canonical WS3-C chain; absence semantics accepted; invalid inputs fail explicitly; governance refusal remains distinct from absence; Chord fixtures and System Probe end-to-end tests pass; provenance and replay evidence retained (disposition §3 closure criteria) |
| Closure authority | Authority act at WS3-D acceptance |
| Fugue reference | NONE FOUND (WS3-C-internal concern; WS3-D unopened) |
| Last determination | `WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01` §3/§6/§12 (2026-12-14) |

## R-22 · RC-WS3C-2

| Field | Record |
|---|---|
| Identifier | RC-WS3C-2 |
| Title | Quoted filter arguments not authorable in Chord string literals — an embedded `"` terminates the string literal, so argument-carrying filter chains cannot be round-tripped from Chord source |
| Origin | WS3-C implementation disclosure (`WS3-C-D3-INTERPOLATOR-IMPLEMENTATION-REPORT-01.md`, fc06 fixture header) |
| Current status | OPEN, DEFERRED TO CHORD LANGUAGE EVOLUTION (disposition §4) |
| Realisation level | Runtime chains provenance-correct for authorable chains (R4); authoring carriage for quoted arguments not round-trippable |
| Owner | WS3-C (carried); destination owner Chord language evolution |
| Destination | Chord language evolution — same destination family as R-03 RC-WS4-1 ("Chorais language/contract evolution, with ECOS-J consultation where plugin/execution-contract formalisation is affected"); by-reference, no duplication |
| Priority | Not separately recorded; does NOT block WS3-D (routing matrix §6) |
| Dependency | A separate **read-only language assessment** is directed (disposition §4): existing escaping support, alternative literal forms, parser/AST representation, IR/EffectiveIR carriage, round-trip fidelity, user-facing readability, grammar blast radius, fixture compatibility. Preferred outcome: reuse existing syntax if unambiguous; any language change SHALL be separately commissioned using `scripts/rebuild_chord_parser.sh` with G4-first amendment, EBNF equivalence, AST preservation and parser-regression controls. **No grammar change is authorised here** |
| Acceptance criteria | Either an accepted and implemented authoring contract with end-to-end evidence, OR an explicit Authority determination retaining the limitation with documented diagnostics and future ownership (disposition §4 closure criteria) |
| Closure authority | Authority determination |
| Fugue reference | NONE FOUND in `.fugue/future/` as a standalone record; aligned with RC-WS4-1's FCQR Stream G lineage (R-03) — no duplicate record created (disposition §7) |
| Last determination | `WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01` §4/§6/§12 (2026-12-14) |

## R-23 · RC-WS3C-3

| Field | Record |
|---|---|
| Identifier | RC-WS3C-3 |
| Title | Legacy non-unit test population — 39 failures + 1 error outside WS3-C's unit-regression scope, accepted as drift pending a narrowly scoped post-WS-3 triage |
| Origin | Executor drift decision recorded 2026-12-14 (evidence `chord-test-all-failures.json`); accepted and directed to triage by disposition §5 |
| Current status | OPEN, SEPARATE TRIAGE REQUIRED (disposition §5) |
| Realisation level | Not applicable (test-estate maintenance obligation) |
| Owner | CHORAIS-MVP-ER-01 (carried); post-WS-3 maintenance; **ownership determined per failure** via the triage matrix |
| Destination | Post-WS-3 maintenance triage. Recorded as a **triage obligation, not automatically an ECOS-J implementation concern** (disposition §7). Triage-matrix routing: plugin identity/admission failures → existing ECOS-J concerns (confirm overlap with R-01/R-02, route without duplication); tool execution failures → WS-2 (genuine defects); HITL-3 historical tests → Authority-reserved (RETAIN / RE-TARGET / RETIRE); environment-dependent failures → test/developer maintenance; current WS-3 regressions if identified → WS-3 corrective work (return for immediate disposition); legacy interpolation registry code (`chord/ir/filter_evaluator.py`, `chord/ir/interpolation_validator.py`) → HITL-3 retirement review, **assessment only, no removal/retirement authorised** |
| Priority | Not separately recorded; does NOT block WS3-D (routing matrix §6); universal remediation is not a prerequisite for WS3-C acceptance |
| Dependency | Triage SHALL reproduce or explicitly classify all 40 outcomes, deduplicate root causes, compare against the accepted baseline, identify production consumers, distinguish genuine defects from obsolete tests, assign an authoritative owner, recommend FIX / RE-TARGET / RETAIN / RETIRE, identify required Authority decisions, preserve the green unit-regression population, and avoid weakening tests solely to obtain passing results (disposition §5) |
| Acceptance criteria | An accepted itemised triage and routing disposition (disposition §5 closure criteria) |
| Closure authority | Authority act accepting the triage disposition |
| Fugue reference | NONE FOUND (maintenance obligation; rides existing authoritative identifiers RC-I11-1/RC-P4-1 where the routing matrix points to ECOS-J concerns — no new identifier invented where an authoritative one exists) |
| Last determination | `WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01` §5/§6/§12 (2026-12-14) |

> **DATED SUPERSESSION — D-REG-1 (2026-12-22, Authority figurativelycthulhu):** the triage-matrix routing phrase above — "tool execution failures → WS-2 (genuine defects)" — is RETIRED **as a WS-2 ownership claim** by Authority determination D-REG-1 (recorded at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01/D-REG-1-REMIT-DETERMINATION-RECORDED-01.md`, issued under `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`). WS-2's governing remit is **Cognitive Orchestration Realisation** (MVP assessment §D3, rebased per WS2-D1..D7, commit `ebbde6d9`). WS3-C tool findings route to the applicable FCQR/ECOS-J/RC owners (RC-I11-1/RC-P4-1/RC-WS5A-TOOL-BINDING-01/RC-WS3C-3/ECOS-J as applicable), **not WS-2**. The original triage text above is preserved verbatim; this annotation changes no other register content and activates no successor destination.

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| WS3-C (stage) | ACCEPTED AND COMPLETE | **WS3-C: ACCEPTED AND COMPLETE WITH CARRIED CONCERNS** (disposition §9, §12); all mandatory WS3-C implementation acceptance gates satisfied; **no further implementation activity remains authorised under WS3-C**; its accepted binding and transformation contracts become mandatory inputs to WS3-D |
| WS3-C realisation | R4 RUNTIME-REALISED | Implementation accepted as **R4: RUNTIME-REALISED** (disposition §2, §12); **no R5 end-user parity determination is made** |
| Evidence accepted | §2 table | Gates C0–C8 SATISFIED; full unit regression 10,398 passed / 12 skipped / zero failures; Chord sanity 124/124; supported vocabulary 13 FilterRegistry built-ins; System Probe conformance demonstrated within WS3-C scope; grammar/parser/AST changes none; XM8 14 individually attributed discrepancies, zero unexplained drift |
| Fixture corpus | 124-fixture baseline ACCEPTED | **124/124 Chord sanity fixtures ACCEPTED** (disposition §2); the fixture corpus continues to be maintained by every subsequent workstream changing Chord semantics |
| R-12 · RC-WS3A-1 | Status unchanged | **DEFERRED** to the declared-binding authoring phase (routing matrix §6); closure requirement: readable, stable authoring contract; does not block WS3-D |
| R-13 · RC-WS3A-2 | Status unchanged | **OPEN** under MVP-GOV1-01 (routing matrix §6); closure requirement: binding-root permission authoring and enforcement contract; **review dependency** for WS3-D |
| R-01 · RC-I11-1 / R-02 · RC-P4-1 | Status unchanged | **OPEN** (routing matrix §6): RC-I11-1 → ECOS-J (plugin identity collision determination); RC-P4-1 → ECOS-J / bridge diagnostics (admission-refusal attribution); neither blocks WS3-D |
| XM8 | Interim preservation accepted | Existing interim XM8 posture **accepted** (disposition §8): fourteen discrepancies individually attributed, no unexplained drift, lockdown manifest unchanged, **consolidated re-freeze remains deferred until WS-3 completion**; exact path-and-digest reconciliation SHALL continue during WS3-D; no re-freeze authorised by this disposition |
| WS3-D | NEXT COMMISSION, NOT OPENED | The Authority directs preparation of **AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-AND-PERSISTENCE-REALISATION-01** (disposition §10): it SHALL consume WS3-A reference resolution, WS3-B result binding and WS3-C transformation chains, implement governed `memory.` root consumption with persistent retrieval across executions, address RC-WS3C-1 (R-21), preserve the existing memory architecture and governance, use System Probe for end-to-end evidence, maintain Chord fixture and documentation-matrix coverage, and preserve interim XM8 discipline. **WS3-D remains unopened pending separate Authority issue** |
| WS-5 | NOT OPENED | WS-5 remains **UNOPENED** (disposition §12) |

**Unchanged by this addendum:** R-04..R-10, R-14..R-20 keep their recorded statuses. This addendum records routing decisions, **not implementation authorisations** (disposition §6); no closed programme is reopened and no Fugue future-concern identifier, owner or destination is superseded (disposition §7). Historical dispositions are preserved unchanged.

End of addendum.

---

## Register addendum — WS3-D Completion Hardening, Addendum H1 recovery concern (additive, 2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (+ ADDENDUM WS3-D-H1 — Failure Recovery Architecture, ADR Candidate Allocation, Future-Concern Preservation). This addendum is **additive Executor recording only** under the hardening commission's investigation-and-records mandate: **no recovery implementation is authorised**, no `docs/adr/` write occurred, no FCQR row was created (FCQR is mutated only by authority acts; promotion path recorded in the concern record's DESTINATION RECONCILIATION). Status changes occur only through Authority decisions (register RC-AC-10). The R-01..R-23 rows above and all prior addenda are preserved unchanged.

### New entry R-24 (WS3-D hardening recovery concern, first recorded here)

## R-24 · RC-WS3D-1

| Field | Record |
|---|---|
| Identifier | RC-WS3D-1 |
| Title | Execution checkpointing, rehydration and failure recovery — no execution-level suspension, checkpoint or rehydration machinery exists in the canonical runtime |
| Origin | WS3-D Completion Hardening (ADDENDUM WS3-D-H1, 2026-12-15) |
| Current status | OPEN, RECORDED — ADR CANDIDATE ALLOCATED, NO IMPLEMENTATION AUTHORISED |
| Realisation level | Not applicable (future architecture; investigation-only under WS3-D hardening) |
| Owner | Chorais Runtime Resilience successor workstream or tranche (to be established by Authority) |
| Destination | Chorais Runtime Resilience successor workstream or tranche (to be established by Authority) |
| Priority | HIGH (addendum §6) |
| Dependency | CAND-0162 ratification; ADR-0113 P3/P4 honoured; no competing memory/binding/output architecture; REC-P1..P8 safety principles |
| Acceptance criteria | REC-01..14 future acceptance matrix (addendum H1 §8 / H1-D7) |
| Closure authority | Authority ratification of the allocated ADR candidate + commissioning of the destination workstream |
| Fugue reference | `H1-D6-RECOVERY-FUTURE-CONCERN-RECORD-01.md` in the hardening work dir (authoritative concern record); promotion path to `.fugue/future/` or FCQR via the destination-establishing authority act |
| Last determination | ADDENDUM WS3-D-H1 §6 (2026-12-15) |

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| R-24 · RC-WS3D-1 / H1 recording | RECORDED, NO IMPLEMENTATION | **RC-WS3D-1 recorded as an OPEN HIGH-priority future concern** (ADDENDUM WS3-D-H1 §6): ADR candidate **CAND-0162** allocated (`.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md`, Status CANDIDATE / PROPOSED ONLY, disposition Authority external); evidence corpus H1-D1..H1-D8 recorded in the hardening work dir; REC-P1..P8 safety principles and REC-01..14 future acceptance matrix specified; **ratification of CAND-0162 is required before any implementation**; no competing recovery mechanism established, no corpus or FCQR write, no source change |

**Unchanged by this addendum:** R-01..R-23 keep their recorded statuses. This addendum records an investigation-only future concern, **not an implementation authorisation**; no existing Fugue future-concern identifier, owner or destination is superseded; ED-15 (federation proof boundaries) is cited as related, not merged.

End of addendum.

---

## Register addendum — WS3-D CLI ratification, Q6 Sutarti CLI future concern (additive, 2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01 (Document 1, §3 Q6: "Sutarti CLI — DEFER WITH EXPLICIT OWNERSHIP"). This addendum is **additive Executor recording only**: no Sutarti surface was modified, no subcommand or flag was added to `sutarti exec`, and no existing Fugue future-concern identifier, owner or destination is superseded. The Q6 determination preserves `sutarti exec` outside the present CLI-alignment implementation and directs preservation of a future concern. A duplicate check was performed: `.fugue/future/future-concern-register.md` contains no existing Sutarti CLI output-option concern (only transport/federation entries ED-09 Potential Tests and a federation-evaluator runtime reference); RC-WS3D-1 (R-24) is unrelated.

### New entry R-25 (Q6 deferred Sutarti CLI alignment, first recorded here)

## R-25 · RC-SUTARTI-1

| Field | Record |
|---|---|
| Identifier | RC-SUTARTI-1 |
| Title | Sutarti CLI output-option alignment — remote composition-status propagation, genuine YAML, explicit format failures, output-option consistency and exit-code correctness deferred from the WS3-D CLI ratification |
| Origin | WS3-D hardening acceptance and CLI ratification (Document 1 §3 Q6, 2026-12-15); originated in H3-D7 CLI alignment assessment |
| Current status | OPEN, DEFERRED WITH EXPLICIT OWNERSHIP — NO SUTARTI MODIFICATION AUTHORISED |
| Realisation level | Not applicable (deferred CLI-contract alignment; `sutarti exec` remains outside the ratified Q1/Q2 canonical surfaces) |
| Owner | Sutarti transport/CLI successor commission (to be established by Authority) |
| Destination | Sutarti transport successor commission or a CLI-alignment successor addendum (to be reconciled with the authoritative Fugue future-concern register by the destination-establishing authority act) |
| Priority | MEDIUM (deferred, not blocking WS3-D or WS-3 closure) |
| Dependency | Q1/Q2 canonical `--output text|json|yaml` contract (ratified); Q4 fail-explicit formatter precedent; `chorais/cli/text_formatters.py`, `chorais/cli/cli_output_wrapper.py` and the sutarti transport remain outside all H4 permitted schedules |
| Required scope when opened | (1) Remote composition-status propagation to the CLI presentation boundary; (2) genuine YAML output support or explicit unsupported-format refusal; (3) explicit format-failure behaviour (no silent substitution); (4) output-option consistency with the ratified canonical vocabulary where the command produces composition results; (5) exit-code correctness for error, refusal and output-failure statuses |
| Acceptance criteria | CLI-PARITY-01..08 families applied to `sutarti exec` where it is execution-equivalent; CP-06/CP-07/CP-10 negative-path equivalents; existing sutarti communication goldens remain green |
| Closure authority | Authority commission establishing the destination and ratifying the Sutarti output contract |
| Fugue reference | H4-D6 §5 (Q6 pointer); this register entry (R-25); promotion path to `.fugue/future/` or FCQR via the destination-establishing authority act |
| Last determination | Document 1 §3 Q6 (2026-12-15) |

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| R-25 · RC-SUTARTI-1 / Q6 recording | DEFERRED, NO MODIFICATION | **RC-SUTARTI-1 recorded as an OPEN deferred future concern** (Q6): `sutarti exec` remains outside the present CLI alignment; the five-point required scope above is preserved for the destination commission; **no Sutarti surface was modified** and none is authorised by the ratification disposition; the wider formatter population classification (H4-D5) retains Sutarti-adjacent formatters in the excluded/uncatalogued population |

**Unchanged by this addendum:** R-01..R-24 keep their recorded statuses. This addendum records a deferral with ownership, **not an implementation authorisation**; no existing Fugue future-concern identifier, owner or destination is superseded.

### New entry R-26 (H4 CLI-A16 residual, first recorded here — AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01 §6)

## R-26 · RC-CLI-A16-1

| Field | Record |
|---|---|
| Identifier | RC-CLI-A16-1 |
| Title | H4 CLI-A16 residual — stale `CHORAIS_OUTPUT_FORMAT` help-text claims in out-of-schedule surfaces (R1/R2), unratified snapshot Row 2 attribution (R4) and unclassified wider formatter population (R3) preserved as a bounded owned concern |
| Origin | WS3-D H4 CLI alignment implementation (H4-D12-AUTHORITY-COMPLETION-RECOMMENDATION-01.md CLI-A matrix, 2026-12-15); accepted WITH RESIDUAL CONCERNS by AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01 (§2, §6) |
| Exact CLI-A identifier | **CLI-A16** — "Help text accurately describes implemented behaviour" — classified **PASS WITH RESIDUALS** in the authoritative H4-D12 completion report; **NOT silently promoted to PASS** (disposition §6 acceptance boundary) |
| Observed limitation | (R1) `chorais/cli/argparse_utils.py` L60–70 retains an unsupported `CHORAIS_OUTPUT_FORMAT` env-var precedence claim — surface outside the H4 permitted schedule; (R2) `chord/cli.py` L51 "overrides CHORAIS_OUTPUT_FORMAT" claim is stale relative to implemented behaviour — XM8-pinned surface; (R4) snapshot fixture Row 2 (`chorais/runtime/cli_lsp_schema_snapshot.json`) awaits Authority ratification as a ledgered attribution; (R3) wider formatter population (H4-D5 §4) contains additional formatter surfaces that may warrant fail-explicit treatment in future. In-schedule Q5 help corrections were completed (H4-D6); none of R1–R4 is a behavioural defect in the ratified scope (H4-D12 §1) |
| Effect on users | **Documentation-level only.** A user reading the R1/R2 help text may be misled into believing an env-var override exists that the implementation does not provide; no runtime behaviour changes. R4 is an XM8 ledger bookkeeping act (the change itself is implemented, tested and ledgered). R3 is a forward-looking classification gap; the in-schedule formatters are fail-explicit and no silent substitution is observed in accepted behaviour |
| Acceptance-boundary assessment (disposition §6) | The residual does **NOT** affect output correctness, governance refusal, type preservation, CLI compatibility or exit-code integrity: CP-01..CP-12 parity (18 tests), SP-H4-01..05 probe evidence, fail-explicit negative tests and the full unit regression (10,541/12/0) all demonstrate accepted behaviour in those five areas. **Accordingly carried as a bounded, explicitly owned concern** per the disposition's "otherwise" clause — NOT returned for an additional pre-closure decision on behavioural grounds |
| Determination | ACCEPTED WITH RESIDUAL CONCERNS (H4 disposition §2/§10). R1/R2 corrections require separate narrow Authority approval (out-of-schedule and pinned surfaces respectively); R4 ratification recommended at the final WS-3 preservation/re-freeze act; R3 deferred to a future formatter-classification commission |
| Owner | Authority figurativelycthulhu (disposition authority); Executor executes any approved correction |
| Future destination | R1/R2 → separate narrow help-text correction approval or explicit accepted-stale disposition; R3 → future formatter-classification commission; R4 → snapshot Row 2 ratification within the final WS-3 consolidated XM8 preservation act |
| Test required for final resolution | R1/R2: CLI help-text assertion tests asserting `--help` output contains no `CHORAIS_OUTPUT_FORMAT` precedence claim for the affected commands; R4: XM8 lockdown recomputation with Row 2 carried as a ratified attribution row; R3: per-formatter negative-path format tests for each newly classified formatter |
| Priority | MEDIUM (documentation/scope residual; not blocking WS3-D or WS-3 closure on behavioural grounds) |
| Closure authority | Authority determination approving R1/R2 corrections (or accepted-stale disposition), ratifying R4, and commissioning R3 classification |
| Fugue reference | H4-D12 CLI-A matrix (CLI-A16 row) and §4 residual table; H4-D6 §3–§5; H4-D5 §4; H4-D10 §2.2/§4 and ledger Row 2; disposition AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01 §6 |
| Last determination | H4 acceptance disposition §6 (2026-12-15) |

### Acceptance determinations recorded by this addendum (R-26)

---

| Entry | Change | Determination |
|---|---|---|
| R-26 · RC-CLI-A16-1 / CLI-A16 residual | RECORDED, NO MODIFICATION | **H4 ACCEPTED WITH RESIDUAL CONCERNS; the single CLI-A qualification (CLI-A16, residuals R1–R4) is preserved as a bounded explicitly owned concern and NOT promoted to PASS**; no behavioural defect in the ratified scope; R1/R2 remain out-of-schedule/pinned pending separate approval; R4 ratification reserved to the final WS-3 preservation act; R3 deferred. **No surface modified by this addendum**; the accepted CLI compatibility contract (disposition §4) is preserved unchanged |

**Unchanged by this addendum:** R-01..R-25 keep their recorded statuses. This addendum records an acceptance qualification with ownership, **not a correction authorisation**; no existing Fugue future-concern identifier, owner or destination is superseded.

---

## Register addendum — CAND-0162 ratified with conditions; ADR-0162 promoted; RC-WS3D-1 deferred to Runtime Resilience commissioning (additive, 2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01 (+ ADDENDUM ADR-0162-GOVERNANCE-01 — mandatory use of established ADR skills, lifecycle and ratification governance). This addendum is **additive Executor recording only**: CAND-0162 was RATIFIED WITH CONDITIONS by the Authority (§2) and promoted to `docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md` under disposition §13 through the established CM-1..CM-5 ADR lifecycle (lifecycle execution record: `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/ADR-LIFECYCLE-EXECUTION-RECORD-01.md`). **No recovery implementation is authorised or performed**; the Runtime Resilience successor tranche is NOT opened; no XM8 manifest change; no remote push.

### Updated entry R-24 (status and destination updated; original R-24 row above preserved unchanged)

| Field | Updated record (ratification disposition §9, D-7) |
|---|---|
| Current status | **OPEN, DEFERRED TO RUNTIME RESILIENCE COMMISSIONING** (was: OPEN, RECORDED — ADR CANDIDATE ALLOCATED) |
| Dependency | CAND-0162 **RATIFIED WITH CONDITIONS** as **ADR-0162** (architecturally ratified, implementation pending); D-1..D-7 binding determinations adopted; REC-P1..P8 safety principles binding; REC-01..REC-14 / REC-G1..G12 adopted as the minimum future acceptance baseline (disposition §12); ADR-0113 remains binding (disposition §10.1); CAND-0144 remains an independent candidate / compatibility watch-item (§10.2); ED-15 and TOC-ECOS-01 unaffected (§10.3) |
| Destination | **ADOPTED (D-7): Chorais Runtime Resilience successor tranche.** Recovery SHALL NOT be absorbed into WS3-D, WS-5 Persona Execution, WS-6 Cluster Cognition or ECOS-J Plugin Formalisation. The disposition establishes the destination but **does not open the successor tranche** — identifier, implementation scope and schedule require separate Authority commissioning (disposition §9 commissioning boundary) |
| Closure authority | Separate Authority commission opening the Runtime Resilience successor tranche, following ADR-0162 as the ratified architecture; ratification of the architecture is complete, implementation authorisation remains reserved |
| Fugue reference | Promoted ADR `docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md`; lifecycle execution record; disposition recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01.md` (addendum alongside); retained H1-D6 concern record and ADR-D1..D10 review corpus |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01 §§2, 9, D-1..D-7 (2026-12-15) |

### Destination reconciliation — no FCQR row created

No `.fugue/future/` view or FCQR row was created by this addendum. Reconciliation reasoning (per H1-D6 RECOVERY FUTURE CONCERN RECORD §4 and the destination-establishing-act rule): **FCQR entries are mutated only by the authority act that establishes the destination programme.** The ratification disposition ADOPTS the Runtime Resilience destination (D-7) but explicitly does **not** open or commission the successor tranche (§9: "This disposition establishes the destination but does not open the successor tranche"). Accordingly the reconciliation required by disposition §9 is recorded here and in the lifecycle execution record only; promotion of RC-WS3D-1 to `.fugue/future/` or an FCQR row occurs via the future destination-establishing Authority act. No duplicate concern was created: RC-WS3D-1 (this entry R-24) is the single authoritative record.

### Acceptance determinations recorded by this addendum (R-24 update)

| Entry | Change | Determination |
|---|---|---|
| R-24 · RC-WS3D-1 / CAND-0162 ratification | STATUS AND DESTINATION UPDATED | **CAND-0162 RATIFIED WITH CONDITIONS** (disposition §2): stage-boundary checkpointing adopted (D-1); execution-private durable Provider-Memory-backed checkpoint persistence adopted subject to lifecycle/retention controls (D-2); ExecutionIdentity wiring and recovery lineage adopted (D-3); dual-mechanism side-effect protection adopted with conditions (D-4); concurrent recovery excluded from minimum viability (D-5); governance reauthorisation and cumulative-budget reconciliation mandatory (D-6); Chorais Runtime Resilience successor tranche adopted as destination (D-7). Controlled promotion to **ADR-0162** executed through the established ADR lifecycle (addendum ADR-0162-GOVERNANCE-01); candidate file removed from `.fugue/work/adr-candidates/` per the CM-2 ACCEPTED rule with provenance preserved in the corpus Origin field, retained review corpus and git history. **All recovery capabilities remain specified, not demonstrated** (disposition §12); **no recovery implementation is authorised** (D-12); WS-3 closure and WS-5 commissioning remain separately reserved (D-13) |

**Unchanged by this addendum:** R-01..R-26 keep their recorded statuses. This addendum records a ratification and lifecycle promotion, **not an implementation authorisation**; no existing Fugue future-concern identifier, owner or destination is superseded; ED-15 remains separate.

End of addendum.

---

## Register addendum — WS3-D final acceptance; RC-WS3C-1 closed by Authority determination (additive, 2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-FINAL-ACCEPTANCE-DISPOSITION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-FINAL-ACCEPTANCE-DISPOSITION-01.md`). This addendum is **additive Executor recording only** under disposition §9. No concern is closed by WS3-D acceptance itself (§6); the single closure recorded here is the **explicit Authority determination of §4**.

### Closure determination — R-21 · RC-WS3C-1 (disposition §4)

| Field | Record |
|---|---|
| Determination | **RC-WS3C-1: RESOLVED AND CLOSED** by explicit Authority determination (disposition §4: "RC-WS3C-1: RESOLVED AND CLOSED") |
| Closure scope | "The closure applies to the accepted absence-semantics contract" — missing-value fallback, explicit null and empty-value treatment, governance-refusal preservation (refusal never converted into a default), typed fallback, chained transformation, provenance and replay — all established by the accepted WS3-D D4 evidence (ABS-01..12 family; integrated journey) |
| Realisation level | R4 RUNTIME-REALISED (disposition §2; no broader R5 determination made) |
| Original entry | The R-21 row above is **preserved unchanged** as the historical record; this section is the closure record |
| Closure authority | AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-FINAL-ACCEPTANCE-DISPOSITION-01 §4 (2026-12-15) |

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| WS3-D | **ACCEPTED AND COMPLETE WITH CARRIED CONCERNS** | Disposition §2/§8: governed memory access, `memory.` resolution, cross-execution persistence, `default`/`exists`, typed transformation, declarative composition output, CLI/programmatic output, integrated System Probe execution, provenance/replay — **R4 RUNTIME-REALISED**, no R5 claim. Accepted evidence: 10,525/12/0 unit, 141/141 sanity, 18 journey tests, 14 DIRECT / 2 COMPOSED, 18 attributed XM8 discrepancies zero unexplained |
| R-21 · RC-WS3C-1 | **CLOSED** (Authority determination §4) | See closure determination above; closure authority is the disposition, not WS3-D acceptance generically |
| R-26 · RC-CLI-A16-1 (H4 residual) | PRESERVED, NOT PROMOTED | Disposition §3: "The H4 residual acceptance criterion SHALL remain explicitly recorded. It SHALL NOT be silently promoted to an unconditional PASS" — CLI-A16 / residuals R1–R4 keep their exact identifier, limitation, owner and resolution conditions in the R-26 row above |
| R-24 · RC-WS3D-1 | Status unchanged | Disposition §5 continuing restrictions: RC-WS3D-1 remains OPEN; Runtime Resilience uncommissioned; no recovery implementation; REC-01..REC-14 remain future acceptance requirements; ADR-0113 remains binding; WS-5 unopened |
| ADR-0162 | PROMOTION ACCEPTED | Disposition §5: lifecycle execution accepted; "ADR-0162: ACCEPTED AND ARCHITECTURALLY RATIFIED"; the recorded numbering (ADR-0161 unallocated), candidate-history and FCQR qualifications are accepted by the Authority |
| RC-WS3A-1, RC-WS3A-2, RC-WS3C-2, RC-WS3C-3, RC-I11-1, RC-P4-1 | Preserved per disposition §6 | No concern closed merely by accepting WS3-D; dispositions recorded in the disposition §6 table (authoring ergonomics deferred; OPEN MVP-GOV1-01; OPEN Chord language evolution; OPEN separate maintenance triage; OPEN ECOS-J; OPEN ECOS-J) |
| XM8 | PRESERVATION PENDING | Disposition §7: interim ledger preserved; consolidated re-freeze request to be prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01; **no manifest modification authorised by this disposition** |

**Unchanged by this addendum:** all other register rows keep their recorded statuses. No implementation authorisation is granted by this addendum; no Fugue future-concern identifier, owner or destination is superseded; no manifest modification.

End of addendum.

---

## Register addendum — WS-3 FCQR currency reconciliation (additive, 2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01.md`). This addendum is **additive Executor recording only** under the act's FCQR recording authority (§2, §4): seven dedicated FCQR Stream G rows (rows 9–15) were added to `.fugue/future/fcqr/INDEX.md`, **by reference to the existing register rows**. No register row above is rewritten; all prior addenda are preserved unchanged; **no concern is closed, reopened, merged or reassigned** (act §1; FCQR-AC-03/09/12); **no implementation authority is conferred** (Stream G rows are catalogue positions only).

### FCQR currency mapping (by reference)

| Register row | FCQR Stream G row | Recording note |
|---|---|---|
| R-24 · RC-WS3D-1 | Row 9 | ADR-0162 linkage preserved in the row; destination = adopted Runtime Resilience successor tranche, NOT opened (ratification D-7) |
| R-22 · RC-WS3C-2 | Row 10 | Quoted-filter authoring limitation preserved verbatim in substance; destination family by-reference to RC-WS4-1 |
| R-23 · RC-WS3C-3 | Row 11 | Itemised test-estate triage obligation preserved, including the ledgered RC-WS3C-3 golden-fingerprint/registry population |
| R-25 · RC-SUTARTI-1 | Row 12 | Five-point deferred scope preserved |
| R-26 · RC-CLI-A16-1 | Row 13 | Exact CLI-A16 residual R1–R4, effect assessment and final-resolution tests preserved; NOT promoted to PASS |
| R-01 · RC-I11-1 | Row 14 | Plugin identity-collision concern preserved; ECOS-J destination |
| R-02 · RC-P4-1 | Row 15 | Refusal-attribution concern preserved; ECOS-J / bridge diagnostics destination |

(The mapping is recorded by reference only; the `INDEX.md` Stream G rows are the authoritative FCQR surface.)

### Additional currency notes recorded by this addendum (no row rewritten)

- **R-12 · RC-WS3A-1:** destination currency — the WS-3 closure disposition §7 concern table records its destination as the **declared-binding authoring language phase**. Recorded by reference; the R-12 row above is preserved unchanged.
- **R-13 · RC-WS3A-2 / MVP-GOV1-01:** unchanged, OPEN under MVP-GOV1-01.
- **R-08 · RC-FCP-1B and R-09 · C-7b:** FCQR Stream G routing preserved; C-7b retains its existing row (untouched); RC-FCP-1B rides the RC-FCP-1 parent row by-reference — no duplicate created (act §3).
- **R-03..R-06 · RC-WS4-1/4/5/6:** existing FCQR rows untouched.
- **ECOS-J developer-documentation concern:** preserved as additive to the RC-I11-1/RC-P4-1 ECOS-J routing (per `FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md`) — not merged, not superseded.
- **Historical GOV, DX and RC lineages:** inspected; no conflicts; no unauthorised status changes (act §4).

**Unchanged by this addendum:** all register rows R-01..R-26 and all prior addenda keep their recorded statuses. This addendum records FCQR currency alignment, not an implementation authorisation; no Fugue future-concern identifier, owner or destination is superseded; no manifest or runtime change.

End of addendum.

## Register addendum — WS5-A corrective acceptance, tool-binding future concern (additive, 2026-12-15)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01.md`, §2 Future-concern registration). This addendum is **additive Executor recording only**: the Authority AUTHORISED registration of RC-WS5A-TOOL-BINDING-01; **no tool-layer implementation is authorised or performed**; no frozen contract is modified; EBC-1B is not weakened; the concern is NOT absorbed into RC-WS5A-P-1..4 (no equivalence determination exists). Equivalent-concern check EXECUTED before identifier allocation: this register (R-01..R-26) and `.fugue/future/` contain no equivalent persona/tool co-execution or provider-binding-impossibility concern; **RC-WS5A-TOOL-BINDING-01 verified unallocated**; next free register number = R-27.

### New entry R-27 (WS5-A tool-layer provider-binding impossibility, first recorded here — issued instrument §2)

## R-27 · RC-WS5A-TOOL-BINDING-01

| Field | Record |
|---|---|
| Identifier | RC-WS5A-TOOL-BINDING-01 |
| Title | Persona and Tool Co-execution Through Canonical Chord Provider Binding |
| Origin | WS5-A SF-3(b) corrective completion tool-layer impossibility finding (`.fugue/state/CHORAIS-MVP-ER/WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md` §9, 2026-12-15); accepted and registration AUTHORISED by AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01 (§2, Final Authority Direction "TOOL-LAYER FUTURE CONCERN: REGISTRATION AUTHORISED") |
| Current status | OPEN, DEFERRED — NO TOOL-LAYER IMPLEMENTATION AUTHORISED |
| Observed limitation | Within the current frozen provider/tool contracts, no literal-CLI Chord composition can execute both a governed persona stage and a successful downstream tool stage. Evidence basis (completion package §9, verified against source): three fixed provider-registry identities in `ProviderBackedWorkspaceAdapter.__post_init__` (`chorais/providers/provider_backed_tools.py` L681–703: `provider.default` / `provider.disabled` / `provider.embedding-only`); Chord `mapKey : IDENTIFIER | PERSONA | CLUSTER` grammar limitation (`Chord.g4` L956–961); fifteen fixed provider-backed tool capability identifiers with KeyError on unknown ids (`chorais/providers/provider_binding_v1.py` L9–25, L203–207); `DefaultProviderAdapter.bind_target` `_unbound_target` fallback → `runtime.tool.provider_not_found` (`provider_adapter.py` L214–227, L120–125); `IntrinsicToolExecutor` exists but is NOT wired into the canonical bootstrap (`chord/bootstrap/run_chord.py`); EBC-1B validates authored provider selection only when the registry is non-empty (`context_builder.py` L263–273/314–324) |
| Effect on WS5-A | None — affects NO COR gate, NO SF4 result and NO PA-16 determination (the accepted WS-3 downstream consumer in the WS5-A conformance population is a persona stage). It bounds any future R5 multi-capability composition claim |
| Owner | Existing provider-binding and frozen-contract governance owner. **Fugue owner verification (2026-12-15):** the affected surfaces are XM8-pinned frozen API/vocabulary surfaces (`_TOOL_CAPABILITY_IDS`, `capability_for_tool_id`, `provider_backed_tools.py` literals — per `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md` §4) governed under the CHORAIS-MVP-ER-01 Authority (figurativelycthulhu) and the XM8 manifest governance machinery; **no separately established successor provider-binding governance owner was found in `.fugue/`**. Final owner designation/verification remains with the destination-establishing Authority act |
| Reconsideration trigger | Commissioning of a multi-capability Chord execution pathway requiring both persona and tool stages |
| Closure requirement | Demonstrate a canonical Chord composition executing both a governed persona stage and a successful tool stage, without weakening EBC-1B or changing frozen contracts without Authority |
| Priority | MEDIUM (deferred; does not affect WS5-A acceptance; bounds future multi-capability realisation claims) |
| Fugue reference | Completion package §9 (`WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md`); issued instrument §2; this register entry (R-27); `.fugue/future/fcqr/INDEX.md` Stream G row (RC-WS5A-TOOL-BINDING-01) |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01 §2 (2026-12-15) |

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| R-27 · RC-WS5A-TOOL-BINDING-01 / tool-layer registration | RECORDED, NO IMPLEMENTATION | **RC-WS5A-TOOL-BINDING-01 registered as an OPEN DEFERRED future concern** per the issued instrument §2; reconsideration trigger and closure requirement preserved as directed; owner recorded with the Fugue verification caveat above; **no tool-layer implementation authorised**; no frozen contract modified; EBC-1B untouched; not absorbed into RC-WS5A-P-1..4 |

**Unchanged by this addendum:** R-01..R-26 keep their recorded statuses. This addendum records a future-concern registration, **not an implementation authorisation**; no existing Fugue future-concern identifier, owner or destination is superseded.

End of addendum.

## Register addendum — WS5-B closure review: C-7b closure and R-17 split obligations (additive, 2026-12-16)

Authority instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-ACCEPTANCE-AND-CONCERN-DISPOSITION-01
(recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-ACCEPTANCE-AND-CONCERN-DISPOSITION-01.md`),
issued under the WS5-B Closure Readiness and Acceptance Checklist and its Addendum WS5-B-CL-01.
Executor: Zed. Evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5B-CLOSURE-READINESS-EVIDENCE-01.md`,
`WS5B-PRESERVATION-AND-CONCERN-DISPOSITION-EVIDENCE-01.md`.

| Entry | Change | Determination |
|---|---|---|
| R-09 · C-7b | **CLOSED** | **C-7b: CLOSE, SUBJECT TO FCQR RECORDING** — the Authority accepted the WS5-B closure-readiness assessment's C7B-01..07 evidence and determined the existing participant-scope contract sufficient for the accepted WS5-B implementation: expected participants determinable from authored source; unexpected participants rejected; missing participants classified; abandoned participants distinguished; participant identity attributable; join eligibility preserved; selected results restricted to eligible participants. No expected-participant-set syntax is required. **Scope qualification preserved verbatim:** "the decision applies to the accepted participant-scope contract, not every conceivable future coordination model." The accepted field-level authoring form is `${joins.J.participants.Ana.output}` (PP16-F09 10/10 end-to-end). FCQR Stream G row updated additively with the closure annotation; FCQR-CURRENT-STATE.md addendum recorded. RC-FCP-1B remains OPEN and unaffected (named-subset relaxed joins remain a separate future language capability) |
| R-17 · Level-S participant work | **RETAIN OPEN WITH SPLIT OBLIGATIONS** | **R-17: RETAIN OPEN WITH SPLIT OBLIGATIONS** — the Authority determined "the WS5-B persona-participation component is satisfied. The original Level-S tool-work obligation remains outstanding and was not authorised under WS5-B." The two components are recorded separately WITHOUT silently narrowing the concern: (a) **Persona-participation component — SATISFIED**: WS5-B Level-S parallel persona participation is realised and accepted (PP-01..PP-20 conformance; E2E-B1..B6 authored end-to-end; join-result consumption through the existing WS3-B contract; refusal/timeout/cancellation/late-result integrity); (b) **Original Level-S tool-work obligation — OUTSTANDING**: the Title's boundary stands as written — "Tool rows inside a `> parallel` stage body become a Level-B `parallel_invocations` block — deferred Level-S participants cannot carry tool work under existing `_extract_parallel_qualifier` behaviour; real-subprocess timing proven at Level-I only". This obligation retains its EXISTING destination ("Future runtime/language assessment", C7A-CLOSURE §6) and is NOT routed to WS5-C (materialisation scope), NOT absorbed into RC-WS5A-TOOL-BINDING-01 (R-27), and NOT closed by WS5-B evidence |

**Unchanged by this addendum:** R-01..R-08, R-10..R-16, R-18..R-27 keep their recorded statuses; WS5-C remains an UNOPENED potential future phase (materialisation scope recorded as a proposal only); WS-6 remains NOT OPENED. The C-7b closure was recorded through FCQR per the instrument's direction ("CLOSE, SUBJECT TO FCQR RECORDING") and does not reopen or re-route any other concern. R-17 remains OPEN pending a separate Authority determination on its outstanding tool-work obligation; the Authority explicitly accepted that persona participation alone does not close R-17.

End of addendum.

## Register addendum — WS5-C future-concern registration: cluster multiplicity and stage model provenance; FC-2 held (additive, 2026-12-16)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01.md`). This addendum is **additive Executor recording only** under the commission's conditional registration authority (§5): registration exercised for the two candidates where authoritative ownership was established under ratified FM-M8 O-1, no exact equivalent exists (E-3), and all allocation conditions passed; **no implementation is authorised or performed**; no cluster activation/unfencing, no provenance schema or runtime change, no frozen contract modified; **FC-2 (providers-`@`) is NOT registered** — E-2 partial overlap with R-27, held without mutation and returned for owner determination (commission §4/§6.2; FC-2 is NOT absorbed into R-27). Equivalent-concern check EXECUTED before identifier allocation: this register (R-01..R-27), `.fugue/future/fcqr/INDEX.md` (Streams A–G) and the WS5-C closure matrices contain no equivalent cluster-multiplicity materialisation concern and no equivalent stage-level model-provenance concern; **RC-WS5C-CLUSTER-MULTIPLICITY-01 and RC-WS5C-STAGE-MODEL-PROVENANCE-01 verified unallocated**; next free register numbers = R-28, R-29. **Namespace disambiguation:** the strings "R-28"/"R-29" occur in the unrelated `docs/audit/reference-implementation-readiness-review-2026/` readiness catalogue (CB-28/CB-29 constitutional-coverage rows — a distinct identifier domain, not this register); no collision exists within the MVP residual-concerns register namespace. Ownership basis (FM-M8 O-1 limbs (1)+(2), documented in `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FC-OWNERSHIP-AND-REGISTRATION-EVIDENCE-01.md` FC-D2): the commission is an applicable Authority instrument explicitly identifying the three-candidate population; the programme's authoritative state-domain records (this register's ownership precedents) establish CHORAIS-MVP-ER-01 as owning programme. Registration ≠ tranche opening (commission §7): recorded destinations are prospective references only.

### New entry R-28 (WS5-C cluster multiplicity conformance, first recorded here — commission §2/§6.1)

## R-28 · RC-WS5C-CLUSTER-MULTIPLICITY-01

| Field | Record |
|---|---|
| Identifier | RC-WS5C-CLUSTER-MULTIPLICITY-01 |
| Title | Cluster Persona `multiplicity: multiple` Materialisation and Downstream Consumption Conformance |
| Origin | WS5-C persona-materialisation assessment — five cluster personas (Arbiter, DivergentExplorer, Mediator, OutcomeReviewer, Synthesiser) inventoried with `object`-typed fields and `multiplicity: multiple`, materialisation **not exercised at any point** (`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-EVIDENCE-01.md` :87-96, :100; M4 static classifications :420-423); preserved unallocated through WS5-C closure (Qualification Q4) and WS-5 overall closure (D-9 candidate 1); registration AUTHORISED conditionally by AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 §5 (conditions verified, E-3) |
| Current status | **CLOSED (2026-12-17)** — see "Register addendum — WS6-C implementation acceptance and R-28 formal closure (additive, 2026-12-17)" |
| Observed limitation | `multiplicity: multiple` materialisation for cluster personas has not been demonstrated end to end: the five cluster personas' object-typed output fields are statically declared (M4) and their multiplicity semantics — whether multiple object outputs materialise as collections, and how `${stages.<StageName>.structured.content.<FieldName>}` references them downstream through the existing WS-3 resolver — are undemonstrated. No cluster execution or consensus capability may be inferred from WS5-C acceptance |
| Effect on WS5-C | None — affects NO WS5-C gate, NO PMR determination and NO closure record; the concern was recorded as WS5-C Qualification Q4 and bounds any future cluster-materialisation realisation claim |
| Owner | CHORAIS-MVP-ER-01 (originating tranche of the accepted PMR evidence; FM-M8 O-1 basis recorded in the FC evidence document FC-D2) |
| Destination | WS-6 cluster execution and cognition — **prospective, NOT OPENED**; reconsideration trigger: WS-6 commissioning or a separate cluster-conformance commission |
| Reconsideration trigger | WS-6 commissioning (or a separately commissioned cluster-conformance assessment) |
| Closure requirement | Demonstrate end-to-end `multiplicity: multiple` materialisation for the cluster personas and downstream consumption through the accepted field-reference contract, without cluster activation/unfencing or consensus implementation outside separate Authority |
| Priority | MEDIUM (deferred; does not affect WS5-C acceptance; standing pauses #1/#2 remain binding on any future implementation — this registration is catalogue-only and does not constitute cluster implementation, activation or unfencing) |
| Fugue reference | WS5-C PMR evidence (`WS5C-PMR-EVIDENCE-01.md`); WS5-C final closure confirmation §8 Q4; WS-5 final closure confirmation §11; FC commission §6.1; FC evidence document FC-D1/FC-D2/FC-D5/FC-D7; this register entry (R-28); `.fugue/future/fcqr/INDEX.md` Stream G row 16 (RC-WS5C-CLUSTER-MULTIPLICITY-01) |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01 §5 (2026-12-17): "R-28: CLOSED" — R-28 formally CLOSED on the concern-specific reconciliation (`WS6C-R28-CONCERN-RECONCILIATION-EVIDENCE-01.md`); the original definition does not require provider-side cardinality enforcement; the accepted contract (authored multiplicity honoured, invalid cardinality fails explicitly) demonstrated UNIT + LIVE incl. two materialised live documents, per-document CIET validation, indexed downstream binding, per-document identity and recorded replay; coverage qualification preserved (DivergentExplorer unit+live; OutcomeReviewer unit; Arbiter/Mediator/Synthesiser shared engine coverage — does not invalidate the demonstrated generic materialisation contract); the original concern definition and historical evidence remain preserved. Prior: AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 §5/§6.1 (2026-12-16) — conditionally registered, E-3 no equivalent, ownership established |

### New entry R-29 (WS5-C stage-level model provenance, first recorded here — commission §2/§6.3)

## R-29 · RC-WS5C-STAGE-MODEL-PROVENANCE-01

| Field | Record |
|---|---|
| Identifier | RC-WS5C-STAGE-MODEL-PROVENANCE-01 |
| Title | Stage-Level Attribution of the Actual Selected Model in Stage Provenance |
| Origin | WS5-C live conformance evidence — stage-provenance `model` field remains **null** on the assessed live path while model identity is attributable at provider-request and wire level (`WS5C-LIVE-RUNNER-01.log` :337, :349; `WS5C-NSO-LIVE-RUNNER-01.log` :67, :136, :215; wire-level attribution :141, :220, :316); preserved through WS5-C closure (Qualification Q3 provenance leg) and WS-5 overall closure (D-9 candidate 3); registration AUTHORISED conditionally by AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 §5 (conditions verified, E-3) |
| Current status | OPEN, DEFERRED — NO PROVENANCE SCHEMA OR RUNTIME MODIFICATION AUTHORISED |
| Observed limitation | Stage-level provenance records do not attribute the actual selected model (field null on the assessed path) although provider/model identity is recorded at request and wire level; accepted WS5-A provenance (authored persona identity/version, provider identity, governance attribution) is satisfied — this is an **enhancement candidate** (classification reserved to the destination owner), not a defect against an accepted contract |
| Effect on WS5-C | None — model identity remains wire-attributable for the accepted baseline; affects NO gate; bounds any future claim that stage provenance fully attributes model identity |
| Owner | CHORAIS-MVP-ER-01 (owner of the accepted WS5-A/WS5-C provenance surfaces; FM-M8 O-1 basis recorded in the FC evidence document FC-D2/FC-D6) |
| Destination | Existing provenance governance — proposed prospective destination WS-7 (Governance/Provenance/Execution Evidence family), **NOT OPENED**; no WS-7 tranche exists |
| Reconsideration trigger | WS-7 commissioning, a separate provenance-enhancement assessment, or any Authority act touching provenance attribution |
| Closure requirement | Stage-level attribution of the actual selected model through an authorised provenance enhancement, preserving accepted provenance contracts |
| Priority | MEDIUM (deferred; Q3 qualification already preserves the wire-level attribution route) |
| Fugue reference | WS5-C live evidence (log locators above); WS5-C final closure confirmation §8 Q3; WS-5 final closure confirmation §11; FC commission §6.3; FC evidence document FC-D1/FC-D2/FC-D6/FC-D7; companion EMR evidence (replay-journal identity work benefits from, but does not own, this attribution); this register entry (R-29); `.fugue/future/fcqr/INDEX.md` Stream G row 17 (RC-WS5C-STAGE-MODEL-PROVENANCE-01) |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 §5/§6.3 (2026-12-16) — conditionally registered, E-3 no equivalent, ownership established |

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| R-28 · RC-WS5C-CLUSTER-MULTIPLICITY-01 | RECORDED, NO IMPLEMENTATION | **Registered as an OPEN DEFERRED future concern** per the FC commission §5/§6.1 (E-3, O-1 ownership established, all §5 conditions verified); destination WS-6 prospective NOT OPENED; standing pauses #1/#2 remain binding on any future implementation; **no cluster implementation, activation or unfencing authorised**; WS-6 NOT OPENED |
| R-29 · RC-WS5C-STAGE-MODEL-PROVENANCE-01 | RECORDED, NO IMPLEMENTATION | **Registered as an OPEN DEFERRED future concern** per the FC commission §5/§6.3 (E-3, O-1 ownership established, all §5 conditions verified); destination provenance-governance successor (prospective WS-7 family) NOT OPENED; **no provenance schema or runtime modification authorised** |
| FC-2 (providers-`@` capability representation) | **NOT REGISTERED — HELD** | **E-2 PARTIAL OVERLAP with R-27** (same frozen provider-binding surface family; different mechanism and consequence — co-execution impossibility vs `@`-identifier representation in capability profiles and governance allowlists); commission §5 authorises registration only for E-3; per FM-M8 O-2 the transfer/destination decision is RETAINED WITHOUT MUTATION and RETURNED FOR AUTHORITY DETERMINATION; FC-2 is **NOT absorbed into R-27**; tracking record and recommendation: the destination-establishing Authority act fixing R-27's provider-binding governance owner should adjudicate FC-2 (link / sibling concern / capability-profile + allowlist split). FC-2 evidence preserved in `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FC-OWNERSHIP-AND-REGISTRATION-EVIDENCE-01.md` (FC-D4/FC-D10) |

**Unchanged by this addendum:** R-01..R-27 keep their recorded statuses; R-27 is not modified, extended or absorbed; all prior addenda preserved unchanged; no concern closed, merged or reassigned; no new `.fugue/work/` population; no manifest or XM8 change; WS-6 NOT OPENED; all thirteen standing pauses in force. This addendum records conditional future-concern registrations and one hold, **not an implementation authorisation**; no existing Fugue future-concern identifier, owner or destination is superseded.

End of addendum.

## Register addendum — provider-binding ownership determination and FC-2 registration as R-30 (additive, 2026-12-16)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01.md`). This addendum is **additive Executor recording only** executing the instrument's conditional FC-2 registration authority (§5) after the ownership hold was discharged by §2 (ONE OWNER, TWO DISTINCT CONCERNS — CHORAIS-MVP-ER-01 confirmed as current governance owner of both R-27 and FC-2 under the FM-M8 O-1 model). **No provider-binding implementation is authorised or performed**; no Chord grammar, provider adapter, transport or frozen-API change; no new successor programme created; no future tranche opened; R-27 remains OPEN, preserved, unmerged. Gates FC2-01..FC2-10 individually evidenced in `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/PB-REGISTRATION-EVIDENCE-01.md` (PB-D1..D10). Re-search executed before allocation (instrument §7): this register (R-01..R-29) contains no `@`-representation concern; `.fugue/future/fcqr/INDEX.md` and FCQR-CURRENT-STATE.md contain no equivalent registration subsequent to the FC hold; **next free register number verified = R-30** (no "R-30" string existed in this register namespace before this addendum). Identifier allocated: **RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01** (record wording per instrument §6, reconciled with the authoritative FC-D evidence FC-D4/FC-D10).

### New entry R-30 (WS5-C providers-`@` capability representation, first recorded here — instrument §5/§6)

## R-30 · RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01

| Field | Record |
|---|---|
| Identifier | RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01 |
| Title | Provider Identity Representation in Capability Profiles and Governance Allowlists (instrument §6 working title) |
| Origin | WS5-C PMR finding — providers-block map keys cannot contain `@` (ChordParseError) while BOTH the capability profile (`capability_profile.providers`) AND the governance allowlist (`governanceMetadata["provider_allowlist"]`) require deployment-form provider identities (`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-EVIDENCE-01.md` :292-294; PMR-D13 row 6 :502 — currently achievable only via the accepted `persona_context_override` seam, harness-only); held NOT REGISTERED through the FC commission (E-2 partial overlap with R-27, FC-D4/FC-D10) and the EMR+FC review (AR-D7/AR-11 returned); ownership hold DISCHARGED by AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01 §2; registration CONDITIONALLY AUTHORISED by §5 and executed after FC2-01..FC2-10 passed individually |
| Current status | OPEN, DEFERRED — NO FROZEN PROVIDER-CONTRACT, CHORD GRAMMAR, PROVIDER-ADAPTER OR TRANSPORT CHANGE AUTHORISED |
| Observed limitation | The accepted provider-binding and authoring contracts do not consistently represent deployment-form provider identities containing `@` in capability profiles and governance allowlists: providers-block authoring rejects `@`-bearing map keys while deployment-form provider identities carry `@`. Whether capability-profile representation and governance-allowlist behaviour require **separate concerns** remains an open successor question (FC-D4(c)) — this registration records the representation concern, not a representation contract |
| Effect on WS5-C | None — affects NO WS5-C gate, NO PMR determination and NO closure record; the finding was recorded as PMR-D13 row 6 and bounds any future claim of universal provider-identity authoring support; the accepted harness seam (`persona_context_override`) remains the only demonstrated route |
| Owner | CHORAIS-MVP-ER-01 — CONFIRMED CURRENT GOVERNANCE OWNER by instrument §2 (owning subject: the programme's provider-binding and frozen-contract governance; FM-M8 O-1; Chord language governance recorded as adjacent, not primary owner) |
| Destination | Provider-binding/frozen-contract governance successor — **NOT YET COMMISSIONED** (instrument §6); no successor programme exists; no tranche opened; any later ownership transfer requires separate Authority (§2) |
| Reconsideration trigger | Commissioning of provider-binding or capability-governance work requiring deployment-form provider identities (instrument §6) |
| Closure requirement | Demonstrate that an accepted `@`-bearing provider identity can be represented, governed and resolved through the applicable authoring and runtime contracts without unauthorised frozen-contract changes (instrument §6) |
| Required evidence | Original WS5-C PMR finding; provider-binding contract inventory; capability-profile representation; governance allowlist behaviour; R-27 non-equivalence determination (instrument §6) |
| R-27 relationship | **E-2 PARTIAL OVERLAP, NON-EQUIVALENT — PRESERVED AND NOT MERGED** (instrument §4): R-27 concerns the impossibility of persona+tool co-execution through canonical Chord provider binding; R-30 concerns the *representation* of `@`-bearing provider identifiers in capability profiles and governance allowlists, independent of whether any composition executes. Overlap is in the provider-binding surface family, not mechanism or consequence. The two concerns MAY share a future implementation commission only after separate scope adjudication (§4). R-27 remains OPEN with wording, evidence, frozen-contract qualifications, reconsideration trigger, closure requirements and historical ownership record unchanged (§3) |
| Priority | MEDIUM (deferred; accepted harness seam exists; does not affect WS5-C or WS-5 acceptance) |
| Fugue reference | WS5-C PMR evidence (`WS5C-PMR-EVIDENCE-01.md` :292-294, :502); AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01 (verbatim, programme history); FC commission §6.2 + FC evidence FC-D4/FC-D10 (`FC-OWNERSHIP-AND-REGISTRATION-EVIDENCE-01.md`); EMR+FC review AR-D7 (`AR-EMR-FC-REVIEW-EVIDENCE-01.md`); this register entry (R-30); `.fugue/future/fcqr/INDEX.md` Stream G row 18 (RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01) |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-PROVIDER-BINDING-OWNER-DETERMINATION-01 §2/§4/§5 (2026-12-16) — ownership confirmed, E-2 non-equivalence preserved, registration conditionally authorised and executed |

### Acceptance determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| R-30 · RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01 | RECORDED, NO IMPLEMENTATION | **Registered as an OPEN DEFERRED future concern** per instrument §5/§6 (ownership hold discharged §2; E-2 non-equivalence preserved §4; FC2-01..FC2-10 all evidenced); destination provider-binding/frozen-contract governance successor NOT YET COMMISSIONED; **no frozen provider-contract, grammar, adapter, transport or frozen-API change authorised**; registration does not constitute implementation commissioning (§10) |
| R-27 · RC-WS5A-TOOL-BINDING-01 | NO CHANGE — PRESERVED (instrument §3) | R-27 remains OPEN; no closure, narrowing or implementation authorised; original wording, evidence, frozen-contract qualifications, reconsideration trigger, closure requirements and historical ownership record preserved verbatim; R-27 is NOT merged with, narrowed by or absorbed into R-30 |
| FC-2 hold (previous addendum row) | HOLD DISCHARGED → REGISTERED AS R-30 | The prior "NOT REGISTERED — HELD" determination is superseded **additively** by this registration; the hold row above is preserved unchanged as history; discharge authority = instrument §2/§5 (D-3/D-4) |

**Unchanged by this addendum:** R-01..R-29 keep their recorded statuses; all prior addenda preserved unchanged; no concern closed, merged or reassigned (R-30 is a NEW registration — R-27 untouched); no new `.fugue/work/` population; no manifest or XM8 change; WS-5 remains CLOSED; WS-6 and WS-7 NOT OPENED; all thirteen standing pauses in force. This addendum records one authorised future-concern registration and the R-27 preservation determination, **not an implementation authorisation**.

End of addendum.

## Register addendum — WS6-C implementation acceptance and R-28 formal closure (additive, 2026-12-17)

**Recording instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01.md`). This addendum is **additive Executor recording only** executing the instrument's §5.2/§9 closure authority: **R-28 is FORMALLY CLOSED (D-4)**; WS6-C implementation is ACCEPTED WITH RECORDED QUALIFICATIONS (§2) with M7 live conformance 20/20 (D-2), FIX-C01..C10 10/10, corrective tests 23/23, targeted corrective regression 768/50, chord sanity 175/175, and the accepted final full-unit baseline 10,946 passed / 12 skipped / 351 subtests (§7); R-17/R-27/R-29/R-30 REMAIN OPEN (D-5); **no other concern is closed, merged, reassigned or renumbered**; WS6-C remains formally OPEN (closure AUTHORITY-RESERVED, D-7); WS6-D and WS-7 remain UNOPENED; the full unit suite is NOT rerun for this recording (§7 passing-suite policy); no runtime, grammar, Registry, EMR, manifest, XM8 or frozen-contract change; no remote push.

**Closure basis (instrument §5.1 + concern-reconciliation evidence):** `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-R28-CONCERN-RECONCILIATION-EVIDENCE-01.md` — the original R-28 closure requirement ("demonstrate end-to-end `multiplicity: multiple` materialisation for the cluster personas and downstream consumption through the accepted field-reference contract, without cluster activation/unfencing or consensus implementation outside separate Authority") does NOT require provider-side cardinality enforcement (verified against the original register entry, the WS5-C PMR evidence and the FCQR Stream G registration record, all quoted verbatim in the reconciliation evidence); the accepted contract is authored multiplicity honoured + invalid cardinality failing explicitly (`runtime.stage.persona_output_cardinality_failed`, whole-invocation, so invalid cardinality cannot produce a successful accepted result). Demonstrated: genuine multiple-document materialisation (M4 unit; M7-FIX live — two strictly parsed CIET-validated documents from actual `gemma4:12b` execution), authored cardinality validation (min 2/max 3 live), per-document CIET validation, typed output preservation, indexed downstream binding (`${stages.Deliberate.members.Branches.outputs.1.branch_id}` live, on the Authority-ratified WS6-C alias-indexed contract from M3/D06), per-document `{member_id, output_index}` identity, recorded replay, and actual live conformance.

### Closure determinations recorded by this addendum

| Entry | Change | Determination |
|---|---|---|
| R-28 · RC-WS5C-CLUSTER-MULTIPLICITY-01 | **CLOSED** | **R-28: CLOSED** by AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01 §5.2 (D-4), on the concern-specific reconciliation; the register row's Current status and Last determination fields are updated additively with the prior OPEN-DEFERRED status preserved through the closure addendum and the prior determination preserved as a "Prior:" entry; the original concern definition (observed limitation, closure requirement, origin evidence) and all historical evidence SHALL remain preserved; FCQR Stream G row 16 updated additively with the closure annotation; **no other concern is closed** (R-17/R-27/R-29/R-30 remain OPEN per D-5); the standing-pause basis of the original registration (pauses #1/#2 binding on future implementation) is preserved as historical record and is not superseded by the closure |
| WS6-C implementation | ACCEPTED WITH RECORDED QUALIFICATIONS | Instrument §2: WS6-C implementation ACCEPTED WITH RECORDED QUALIFICATIONS; accepted capabilities enumerated in §3 (aliases; Effective IR PPRST; Strategy-A stable logical member IDs; alias-authoritative references; indexed WS-3 output binding; R-28 materialisation; typed outputs; governance eligibility; deterministic non-privileged agreement; dissent/abstention; collective provenance; per-document EMR identity; collective-result journalling; recorded replay; governed live LLM conformance); continuing architectural boundary recorded in §3 (Chairman-free; no privileged Arbiter; no consensus-engine wiring; no general CSP execution; no predicate evaluation; no Registry modification; no mesh rebinding/distributed recovery); WS6-C remains IMPLEMENTATION ACCEPTED, NOT YET CLOSED — formal closure AUTHORITY-RESERVED (D-7) |
| Qualifications Q1–Q5 | PRESERVED | Instrument §6 qualifications remain visible in the WS6-C acceptance record: **Q1** durable restart NOT demonstrated (journal in-memory); **Q2** model attribution (actual `gemma4:12b` wire-evidenced while the canonical "default" representation remains — R-29 and R-30 remain OPEN); **Q3** cardinality enforced after materialisation, not provider-side; **Q4** truthy dissent-field interpretation remains the accepted bounded implementation without implying broader semantic understanding of disagreement; **Q5** XM8/XM7 corrections pending separate Authority execution. These qualifications do not block implementation acceptance |

**Unchanged by this addendum:** R-01..R-27 and R-29/R-30 keep their recorded statuses; all prior addenda preserved unchanged; no concern other than R-28 closed, merged or reassigned; no new `.fugue/work/` population; no manifest or XM8 change (XM8 locked `7d4c4093…`/399 pending the separate preservation act; XM8/XM7 corrections remain SEPARATELY AUTHORISED per D-6 — **no manifest edit until that act issues**); pause #1's WS6-C exception remains active until formal closure; pause #2 retained; pause #5 and O-R10 binding; consensus engine unwired; WS6-D and WS-7 unopened; all thirteen standing pauses otherwise in force; HEAD `6217047b…` unchanged; no commits; no remote push. This addendum records an implementation acceptance and one authorised concern closure, **not a new implementation authorisation**; no existing Fugue future-concern identifier, owner or destination other than the closed R-28 position is superseded.

End of addendum.

## Register addendum — LE-M4 branch-body goto future language concern (additive, 2026-12-21)

**Registration basis:** Executor-recording registration under direct user direction during LE-M4 execution (Authority figurativelycthulhu engagement, 2026-12-21) — recorded as a catalogue position pending Authority ratification at the next acceptance instrument; **catalogue-only, no implementation authority conferred**. Re-search executed before allocation: this register (R-01..R-30) contains no branch-body-transition or conditional-control-flow language concern; `.fugue/future/fcqr/INDEX.md` Stream G and FCQR-CURRENT-STATE.md contain no equivalent registration; **next free register number verified = R-31** (no "R-31" string existed in this register namespace before this addendum). Identifier allocated: **RC-WSLE-BRANCH-GOTO-01**.

## R-31 · RC-WSLE-BRANCH-GOTO-01

| Field | Record |
|---|---|
| Identifier | RC-WSLE-BRANCH-GOTO-01 |
| Title | goto Authorability Inside Conditional (if/else) Branch Bodies |
| Origin | LE-M4 execution observation (2026-12-21) — while authoring the DARK04 error-stage body-gate fixtures (`tests/unit/test_wsle_m4_error_stage.py`), a fixture conditional body carrying `goto End` failed at parse (`ChordParseError: missing token near 'goto' expected '[', '}'`), tracing to the pre-existing accepted WS6-D D2 LANG-D07 fail-closed grammar contract: branch bodies admit only invocations, bindings and nested conditionals; goto/when/on_error transitions are branch-inadmissible (spec/chord.ebnf :583-584, :622-626; grammar-level pin `test_ws6d_d2l1_grammar.py` :331-335, "goto/with/as are excluded from branch bodies at grammar level (LANG-D07)"). Recorded as an FCQR future language concern on direct user direction during LE-M4 |
| Current status | OPEN, DEFERRED — NO CHORD GRAMMAR, PARSER, AST/IR OR RUNTIME CHANGE AUTHORISED |
| Observed limitation | Authored Chord cannot perform a conditional stage transition: `goto` (and the other transition statements `when`/`on_error`) cannot be written inside an `if`/`else` branch body, so a stage's outgoing routing cannot depend on evaluated data at the statement level. The limitation is a deliberate accepted fail-closed posture (LANG-D07 determinism), not a defect against any accepted contract; whether and how branch-admissible transitions should be realised — including determinism, ordering, ambiguity and evidence requirements — is an open successor language-design question |
| Effect on LE-M4 | None — DARK04 fixtures were corrected to use branch-legal bodies (invocations inside the conditional); no gate, acceptance population or milestone outcome depends on branch-body goto; bounds any future claim of unconditional author expressiveness in conditional control flow |
| Owner | CHORAIS-MVP-ER-01 (current programme; Chord language governance adjacent to WS-LE) |
| Destination | Chord language evolution — WS-LE successor or future language commission, **NOT OPENED** |
| Reconsideration trigger | Any Chord conditional/control-flow language commissioning, any proposal touching branch-body admissibility (LANG-D07), or WS-LE final-closure successor planning |
| Closure requirement | Author-reachable conditional transition semantics through an authorised language commission, preserving LANG-D07 determinism intent, canonical evidence, and replay compatibility |
| Priority | LOW (deferred; deliberate accepted posture; affects no gate) |
| Fugue reference | spec/chord.ebnf :579-584, :622-626; `tests/unit/test_ws6d_d2l1_grammar.py` :331-335 (LANG-D07 grammar pin); LE-M4 DARK04 fixture observation 2026-12-21; this register entry (R-31); `.fugue/future/fcqr/INDEX.md` Stream G row 19 (RC-WSLE-BRANCH-GOTO-01) |
| Last determination | Executor-recording registration under direct user direction (2026-12-21) — catalogue position only, subject to Authority ratification |

**Unchanged by this addendum:** R-01..R-30 keep their recorded statuses; all prior addenda preserved unchanged; no concern closed, merged or reassigned (R-31 is a NEW registration); no grammar, parser, AST/IR or runtime change; no new `.fugue/work/` population; XM8 LOCKED (`43060214…`/405); all thirteen standing pauses in force. This addendum records one future-concern catalogue registration, **not an implementation authorisation**; the LANG-D07 fail-closed posture remains binding grammar-level accepted behaviour.

End of addendum.

## Register addendum — WS-LE block-scope and primitive-admissibility future ECOS concern (additive, 2026-12-22)

**Registration basis:** Executor-recording registration executing AUTHORITY-CHORAIS-MVP-ER-01-WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-COMMISSION-01 §11 (recorded verbatim at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`, 2026-12-22) — recorded as a catalogue position pending Authority ratification at the next acceptance instrument; **catalogue-only, no implementation authority conferred**. Re-search executed before allocation: this register (R-01..R-31) contains no block-scope/primitive-admissibility coherence concern; `.fugue/future/fcqr/INDEX.md` Stream G and FCQR-CURRENT-STATE.md contain no equivalent registration; **next free register number verified = R-32** (no "R-32" string existed in this register namespace before this addendum). Identifier allocated per commission §11: **RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY**.

## R-32 · RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY

| Field | Record |
|---|---|
| Identifier | RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY |
| Title | Chord Block × Primitive Admissibility Coherence, Scope Consistency and Dead/Reserved Vocabulary Remediation |
| Origin | WS-LE BLOCK-SCOPE assessment (2026-12-22) under the recorded commission §1/§11: complete block × primitive admissibility matrix (D04), 19 analytical probes, keyword-toil analysis of `tool`/`goto`/`stage`/`when`. Evidence: `WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-REPORT-01.md` D01..D13 + F01..F20 + AC01..AC20 |
| Current status | OPEN, DEFERRED — NO CHORD GRAMMAR, PARSER, AST/IR OR RUNTIME CHANGE AUTHORISED |
| Purpose | Ensure Chord's block and primitive admissibility contracts become coherent, documented and deliberately governed **no later than ECOS programme completion** (commission §11 deadline: programme-level remediation target, not immediate implementation authority) |
| Classified findings (report §12) | (1) branch/loop/with/as body exclusions — INTENTIONAL RESTRICTION; (2) define stage-level publication — INTENTIONAL RESTRICTION; (3) `when` dead vocabulary (0 real corpus uses) + `when true` canonicalisation boundary confusion — DOCUMENTATION GAP; (4) `tool` prefix DX-redundant inside `: tool` stages, 140 unanchored stages — DOCUMENTATION GAP + DX successor candidate; (5) mandatory `goto` sequencing toil, `implicit_next` metadata runtime-unconsumed (builder :1208-1224, grep-verified zero runtime consumers), G.2.4 comment misleading — BINDING/EVIDENCE GAP candidate + INTENTIONAL no-implicit-fall-through core; (6) P01 success-shaped silent truncation (zero-outgoing → terminate_success; declared stage silently never runs) — INTENTIONAL RESTRICTION + DOCUMENTATION GAP; (7) `stage X: memory` parses/lowers/materialises but runtime dispatch fails loud `runtime.stage.unsupported_stage_type` — IMPLEMENTATION GAP (grammar/runtime divergence); (8) `terminal` stage type + `default`/`never` transition kinds reserved-but-unreachable (chorais/scena/ast.py :438-441) — D + DOCUMENTATION GAP; (9) branch-body goto/when/on_error exclusion — owned by R-31 (linked, status UNCHANGED); (10) persona/cluster/custom-stage body execution paths exist but not directly probed — honest C-cell evidence note |
| Remediation priority (report D13) | P1 sequencing default decision (implicit fall-through vs ratified mandatory-goto, resolving the only silent-result-loss hazard found); P1 memory-stage divergence resolution (dispatch branch or grammar withdrawal — one MUST happen by ECOS completion); P2 `when` vocabulary documentation-or-withdrawal + boundary message; P2 `tool` prefix/anchor DX defaults; P3 reserved-vocabulary disposition; P3 C-cell probe completion |
| R-31 relationship | **LINKED SUB-CONCERN — NOT MERGED, NOT MUTATED.** R-31 (RC-WSLE-BRANCH-GOTO-01) keeps its exact originating restriction (LANG-D07 branch-body exclusion), its accepted fail-closed behaviour, its OPEN/DEFERRED status and its successor ownership; R-32 owns whole-language block×primitive coherence of which the branch exclusion is one named input |
| Owner | CHORAIS-MVP-ER-01 (current programme; successor ownership to be determined by Authority — successor programme ECOS named by commission §1) |
| Destination | Chord language evolution — ECOS programme (remediation deadline: ECOS programme completion), NOT OPENED |
| Reconsideration trigger | Any ECOS Chord language-design commissioning; any proposal touching block-body admissibility, sequencing defaults, stage-kind dispatch vocabulary, or reserved language tokens |
| Closure requirement | All classified findings dispositioned: intentional restrictions documented as deliberate; implementation gaps (memory-stage divergence) resolved or explicitly Authority-waived; documentation gaps closed; reserved vocabulary dispositioned; coherent block model documented and tested by ECOS completion |
| Priority | MEDIUM (programme-deadline-bounded; affects no WS-LE gate) |
| Fugue reference | Commission §11/§12; `WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-REPORT-01.md` (D04 matrix, §12 taxonomy, §13 priority); spec/chord.ebnf :585-653; chord/ir/builder.py :1926-1937, :1952-1955, :1208-1224; chorais/runtime/stage_executor.py :1055-1081; chorais/runtime/transition_router.py :157-593; chorais/scena/ast.py :438-441, :617-655; chorais/scena/validation/passes/stage_validation.py :37; BLOCK-FIXTURES probes (scratch, uncommitted); this register entry (R-32); `.fugue/future/fcqr/INDEX.md` Stream G row 20 |
| Last determination | Executor-recording registration per commission §11 (2026-12-22) — catalogue position only, subject to Authority ratification |

**Unchanged by this addendum:** R-01..R-31 keep their recorded statuses (R-31 explicitly LINKED, not mutated — remains OPEN/DEFERRED); all prior addenda preserved unchanged; no concern closed, merged or reassigned (R-32 is a NEW registration); no grammar, parser, AST/IR or runtime change (tracked tree unchanged at `15d0a2ce`); no new `.fugue/work/` population; XM8 LOCKED (`43060214…`/405); all thirteen standing pauses in force. This addendum records one future-concern catalogue registration, **not an implementation authorisation**; the assessment that produced it was analysis-only.

End of addendum.


## Register addendum — WS-11 understanding continuity future concern (additive, 2026-12-22)

**Registration basis:** Executor-recording registration executing AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 §B4 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01/COMMISSION-ISSUED-01.md`, 2026-12-22) — recorded as a catalogue position pending Authority ratification at the next acceptance instrument; **catalogue-only, no implementation authority conferred**. Re-search executed before allocation: this register (R-01..R-32) contains no understanding-continuity or knowledge-reuse concern; `.fugue/future/fcqr/INDEX.md` Stream G and FCQR-CURRENT-STATE.md contain no equivalent registration; **next free register number verified = R-33** (no "R-33" string existed in this register namespace before this addendum). Identifier allocated per commission §B4 (Authority-proposed in the instrument): **MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01**. Formal FCQR (R-NN) registration is NOT performed by this addendum — the FCQR catalogue is separately governed; the complete FCQR registration proposal is preserved in `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FR-D4-WS11-FUTURE-CONCERN-REGISTRATION-AND-OWNERSHIP-ASSESSMENT-01.md` (FR-D6 D-FR-1 routes it to the Authority).

## R-33 · MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01

| Field | Record |
|---|---|
| Identifier | MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01 |
| Title | Understanding Continuity and Reuse |
| Origin | CHORAIS-MVP-ER-01 / WS-11 (desirable work unit, tranche-map L5; tranche-opening act L53); Instrument B §B4 of AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01; registration assessment `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FR-D4-WS11-FUTURE-CONCERN-REGISTRATION-AND-OWNERSHIP-ASSESSMENT-01.md` |
| Current status | OPEN / NOT COMMISSIONED — HIGH VISIBILITY / SEQUENCING RESERVED — FUTURE CONCERN / STRATEGIC CAPABILITY — no implementation, no contract, no acceptance gate conferred by registration |
| Observed limitation | No ratified mechanism exists for continuity of understanding across execution boundaries, reuse of previously established knowledge, knowledge provenance and admission (Chorais-side), governance of retained or reused understanding, deterministic identity and attribution of reused understanding, or the boundary between knowledge continuity and mutable execution state. The nine assessment subjects (Instrument B §B4) are assessment subjects, NOT newly ratified implementation requirements. Adjacent estates exist but none covers the Chorais-side boundary: Lattice/Engram estate realised on the Lattice side with zero Chorais cross-references (destination assessment §D5); WS-7 journal/replay guarantees CLOSED and unchanged; persistent memory an advanced-semantics residue (WS3-D) |
| Effect on WS-11 | WS-11 remains a desirable tranche work unit, NOT STARTED; registration does not start, commission, scope or estimate WS-11; WS-10/WS-8 mappings (FR-D3/FR-D2) unaffected |
| Owner | **PRIMARY OWNER: AUTHORITY DESIGNATION PENDING** — no owner invented; CHORAIS-MVP-ER-01 is the recording programme only; final owner designation reserved to a destination-establishing Authority act |
| Destination | Undetermined — DX / RC / ECOS-F successor candidates assessed against the nine subjects WITHOUT bulk assignment (FR-D4 §3): DX is a consumption lens and unplaced programme candidate (ROADMAP ADDENDUM CR-1); RC is a Reference Conformance lens that authorises nothing (PROGRAMME-CONSUMPTION-GUIDE §5); ECOS-F successor holds knowledge-runtime foundations but no Chorais-side consumer mandate. Destination established only by separate Authority |
| Reconsideration trigger | (a) WS-11 disposition at MVP programme acceptance/closure; (b) commissioning of Chorais→Lattice consumer work (FR-D3 §4 residuals); (c) ECOS-F:17 resumption / F:18 or knowledge-tract commissioning; (d) any Authority act addressing WS3-D advanced-memory or R-02 admission-refusal boundaries |
| Closure requirement | A destination-establishing Authority act designates owner and destination; the designated owner then adjudicates each of the nine subjects (adopt / split / delegate / retire with recorded disposition — never silently) with evidence-grounded determination |
| Required evidence | Instrument B §B4; FR-D4 §2-§4 (subject cross-references, destination boundary assessment); FR-D3 §3-§4 (Lattice coverage and unowned consumer residuals); MVP-PC-D2 desirable inventory and residue table; R-01/R-02/R-27/R-30 relationship notes; WS-7 closure record |
| Priority | HIGH VISIBILITY / SEQUENCING RESERVED (per Instrument B) |
| Fugue reference | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` L5; `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` L29 + `:24` entry; `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01.md` L53; COMMISSION-ISSUED-01.md §B4; FR-D4 (this assessment); MVP-RESIDUAL-CONCERNS-REGISTER-01.md R-01/R-02/R-27/R-30; `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-PC-D2-REMAINING-DESIRABLE-MILESTONE-INVENTORY-01.md`; this register entry (R-33) |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 §B4 (2026-12-22) — registration commissioned as HIGH-VISIBILITY FUTURE CONCERN with owner designation pending |

**Unchanged by this addendum:** R-01..R-32 keep their recorded statuses; all prior addenda preserved unchanged; no concern closed, merged or reassigned (R-33 is a NEW registration); no grammar, parser, AST/IR or runtime change; no new `.fugue/work/` population; XM8 LOCKED (`43060214…`/405); all thirteen standing pauses in force. This addendum records one future-concern catalogue registration, **not an implementation authorisation**; the routing assessment that produced it was analysis-only.

End of addendum.

---

## Register addendum — CCE equal-score tiebreak MVP-extension concern (additive, 2026-12-24)

**Registration basis:** Executor-recording registration executing the Authority sign-off of the WS-9 Presence Visual Polish Cycle (recorded at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS9-VISUAL-POLISH-CYCLE-SIGN-OFF-01/SIGN-OFF-RECORDED-01.md`, 2026-12-24). The Authority instruction of record parks the Turn-4b residual finding as "a potential MVP extension piece of work". Executor-recording precedent R-30..R-33 applies. **Re-search executed before allocation:** this register (R-01..R-33) contains no CCE score-tiebreak concern (CCE ranking/tie behaviour appears only inside D-10/D-12 cycle evidence and no register entry addresses tiebreak policy); **next free register number verified = R-34** (no "R-34" string existed in this register namespace before this addendum). The FCQR catalogue is untouched.

## R-34 · RC-WS6D-CCE-SCORE-TIEBREAK-01

| Field | Record |
|---|---|
| Identifier | RC-WS6D-CCE-SCORE-TIEBREAK-01 |
| Title | CCE equal-score tiebreak policy for the `highest_rank_to_typed_decision` adapter |
| Origin | CHORAIS-MVP-ER-01 / WS-9 visual polish cycle Turn 4b residual finding (cycle ledger D-12 residual); Authority parking direction 2026-12-24 (sign-off record §5) |
| Current status | OPEN / NOT COMMISSIONED — MVP-EXTENSION CANDIDATE — no implementation authority conferred by registration |
| Observed behaviour | Under the accepted WS6-D CCE arbitration (`highest_rank_to_typed_decision`, mode `cce_only`, `fail_explicit`), a genuine equal-score tie between DISTINCT member documents (cycle Turn 4b live repro: both 0.75/democracy on divergent per-member rubric prompts) resolves `cce_ranking_tie` → non-DECIDED collective outcome / NO_AGREEMENT. This is TRUTHFUL behaviour under fail-explicit, not a code defect; the cycle fixtures and demos present it honestly. The cause is the absence of any score tiebreak after ranking equality in the CCE adapter decision function |
| Required change (if commissioned) | A score-tiebreak policy in `highest_rank_to_typed_decision` (e.g. deterministic ordering rule, secondary criterion, or documented deliberate-tie semantics). This is a **CCE-adapter core change requiring separately governed Authority** — NOT a fixture, demo or Sutarti change |
| Explicit exclusions | No change to the guided/unguided ws6d fixtures (deliberate like-for-like controls); no change to `chorais/runtime/cce_adapter.py` ranking reads (`document.score` → `document.confidence` → engine fallback); no weakening of `fail_explicit`; no dissimulation of ties as agreements |
| Effect on existing surfaces | None — fixtures/tests are NOT blockers; the standing regression of record (11,981/3 attributed/12/412) is unaffected; no qualification is waived |
| Owner | Undetermined — CHORAIS-MVP-ER-01 is the recording programme; owner designated only by a commissioning Authority act |
| Destination | MVP-extension candidate (per Authority parking direction); alternatively routeable to a WS6-D/RC successor by the commissioning act |
| Reconsideration trigger | (a) MVP programme closure successor-handover reconciliation; (b) any future WS6-D CCE policy commission; (c) any demo/user-visible tie resolution requirement from ECOS or DX work consuming cluster execution |
| Closure requirement | A commissioning Authority act decides: implement a tiebreak policy (with its own acceptance gates and regression), or ratify deliberate-tie semantics as the accepted long-term behaviour |
| Required evidence | Cycle ledger D-12 + Turn 4b verification (`CYCLE-LEDGER-PRESERVED-01.md`, preserved at the sign-off history directory); live repro evidence `turn4-stdlib-live-output.json`; sign-off record §5 |
| Priority | LOW-URGENCY / VISIBILITY PRESERVED — parked by Authority direction, must not silently disappear |
| Fugue reference | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS9-VISUAL-POLISH-CYCLE-SIGN-OFF-01/` (SIGN-OFF-RECORDED-01.md + CYCLE-LEDGER-PRESERVED-01.md); `.fugue/work/WS9-PRESENCE-VISUAL-POLICY-CYCLE-01/` (cycle work area, preserved); session-log `:29-ws9-visual-polish-cycle-signed-off`; this register entry (R-34) |
| Last determination | Authority sign-off 2026-12-24 — parked as a potential MVP extension piece of work; NOT COMMISSIONED |

**Unchanged by this addendum:** R-01..R-33 keep their recorded statuses; no concern closed, merged or reassigned (R-34 is a NEW registration); no CCE-adapter or fixture change (the tiebreak is explicitly NOT implemented); no grammar, parser, AST/IR or runtime change; XM8 LOCKED (`43060214…`/405); all thirteen standing pauses in force. This addendum records one concern registration, **not an implementation authorisation**.

End of addendum.
