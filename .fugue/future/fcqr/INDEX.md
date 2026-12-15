# Future Concerns & Open Questions Register (FCQR)

**Registry:** FCQR — single governance destination for concerns, deferred
risks, open authority questions, successor opportunities, and external
dependencies inherited from historical programmes.
**Status:** OPEN · ACTIVE · AUTHORITATIVE
**Opened:** 2026-11-25 by **AD-FCQR-OPEN-01** (verbatim receipt:
`AUTHORITY-AD-FCQR-OPEN-01.md`, this directory)
**Predecessor programmes:** ALPHA-DEMO (HISTORICAL) · DEMO-ALIGNMENT
(HISTORICAL) — both COMPLETE · CLOSED; successor work draws from this
register rather than reopening either programme.

> **This registry is a derived catalogue, never an authority grant.** Each
> row records ID, classification, origin, description, priority and the
> agreed *destination* (suggested consumption audience — not assigned
> ownership, an accepted transfer, or a commissioned programme). Disposition
> authority rests with the named successor authority for each item. The
> register owns the catalogue; successor authorities own disposition
> (opening act, Register Determination).

---

## Classification Model

| Class | Meaning |
|---|---|
| **FC** | Future Concern — a known issue, opportunity, dependency, or limitation with an agreed destination |
| **OQ** | Open Question — an authority decision that remains unresolved |
| **TD** | Technical Debt — known implementation debt |
| **EX** | External Dependency — items requiring independent programme or authority action |

## Ownership Determination (AD-FCQR-OPEN-01)

- ALPHA-DEMO owns **none** of these items.
- DEMO-ALIGNMENT owns **none** of these items.
- The register owns the catalogue.
- Successor authorities own disposition.

## Change Rules

1. The register is mutated only by authority acts that change register
   state (opening act, prioritisation reviews, disposition acts) — the
   R-2 discipline applied to programme registries extends here.
2. Item IDs are stable. New items enter by authority act; exits are
   recorded dispositions (DISPOSITIONED / SUPERSEDED / CONVERTED TO
   PROGRAMME WORK), never silent removal.
3. Priorities are the initial queue from the opening act; they may be
   restated only at prioritisation reviews (next: **FCQR-1**).
4. Contradiction rule: where a row's detail lives in an underlying
   record (risk register, debt register, DX record, ADR, authority act),
   the underlying record wins; this catalogue is by-reference.

---

## Stream A — Platform & Runtime

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-03 | FC | AL:4 | Distributed sutarti.cluster commission | Medium | Future Distributed Runtime Programme | `tests/results/DEMO-ALIGNMENT/DEMO-AL-4/` recovery register |
| DA-FC-04 | FC | AL:3 | MeshPropagation authority decision | Medium | Runtime Architecture Review | `AL3-WP3-MESHPROPAGATION-DISPOSITION.md` (dispositioned RETAIN; estate `sutarti/mesh/clustering.py`; DELETE prohibited) |
| DA-FC-05 | FC | AL:4 | Presence stability-route recovery | Low | Presence Recovery Stream | AD-AL4-WP2-REVIEW-01 R-8 (dormant presence stability routes) |
| DA-FC-06 | FC | AL:4 | Telemetry engine wiring | Low | Runtime Wiring Review | AL:4 recovery register (engine-side wiring beyond the recovered surface) |
| DA-FC-07 | FC | AL:4 | Node-detail producer | Low | Runtime Surface Review | AL:4 recovery register |

## Stream B — Demonstration & Validation

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-15 | FC | AL:5 | Networked demo scenario | Medium | Demonstration Programme | `AL5-WP1-RISK-REGISTER.md` (P1 queue) |
| R-11 | FC | AL:5 | Browser-level E2E validation | Medium | Networked Demonstration Package | `AL5-WP1-RISK-REGISTER.md`; AD-AL5-WP2-REVIEW-01 §6 (bounded, non-blocking) |
| R-12 | FC | AL:5 | External Ollama dependency validation | Medium | Networked Demonstration Package | `AL5-WP1-RISK-REGISTER.md`; AD-AL5-WP2-REVIEW-01 §6 |
| AD-FC-01 | FC | AL:4 | Chaos recovery exploration | Medium | DX Recovery Programme | **Detailed record: `../dx/DX-FC-CHAOS-01-chaos-capability-recovery.md`** (routed by AD-AL4-CLOSE-01 §4–§5) |
| AD-FC-02 | FC | AL:4 | Stress recovery exploration | Medium | DX Recovery Programme | **Detailed record: `../dx/DX-FC-STRESS-01-stress-capability-recovery.md`** (routed by AD-AL4-CLOSE-01 §4–§5) |

## Stream C — Governance & Authority Questions

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-09 | OQ | AL:2 | GV-04 mock-backend acceptability | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (pending authority call) |
| DA-FC-10 | OQ | AL:2 | SP-03/SP-04 disposition approvals | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 |
| DA-FC-11 | OQ | AL:2 | Default-value recalibration | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (F-1 recalibration) |
| DA-FC-12 | OQ | AL:2 | DS-01 defining-message disposition | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (DS-01 intake gap) |
| DA-FC-13 | OQ | AL:2 | OP-10 / US-04 closure confirmation | Low | Governance Decision Board | DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 — **CLOSED 2026-11-25** (AD-FCQR-1-REVIEW-01 §4; substantive verification supplied by AL5-WP2 R-06, AD-AL5-WP2-REVIEW-01 AC-7; removed from future FCQR cycles) |

## Stream D — Technical Debt

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-14 | TD | AL:5 | `_error_payload` recursion defect | Medium | Runtime Hardening | **R-15 CARRIED RISK** (`sutarti/cli/client.py:35`); AD-AL5-WP2-REVIEW-01 §6. Handling rule: never trigger; never fix without authority |
| DA-FC-08 | TD | AL:2 | DV-07 removal execution | Low | Security Housekeeping | programme-debt-register; DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §7 (DV-07 unexecuted) |
| DA-FC-16 | TD | AL:2 | Narrative/citation drift monitoring | Low | Governance Monitoring | programme-debt-register §A (A2/A3 adjacent — see Stream E) |

## Stream E — External Governance Dependencies

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| DA-FC-17 | EX | XM8 | Re-freeze authority event | ~~High~~ — **CLOSED 2026-11-25** | XM8 Authority | **CLOSED** — Outcome A REFREEZE NOW executed: `XM8-REFREEZE-EXECUTION-01.md` (this directory) under `AUTHORITY-AD-XM8-REFREEZE-01.md`; review `XM8-REFREEZE-REVIEW.md`; new authoritative frozen digest `c9561e0689b82006fadd70ec863b4a8bf1117c7158444e64d75690e9fead8893` (historical digest `72586f2b…8c6` preserved; supersession by citation) |
| DA-FC-18 | EX | AL:1 | CAND-0146 ADR promotion | Medium | Architecture Authority | AD-DA-01 (pre-promotion execution authority — promotion itself authority-reserved) |
| A2 | EX | Inherited | Cross-node stub disposition | Medium | Successor Architecture Review | programme-debt-register §A |
| A3 | EX | Inherited | Suite-green destination activity | Medium | Successor Architecture Review | programme-debt-register §A |
| §B-1..9 | EX | Debt Register | Standing constraints (B1–B9) | As Recorded | Independent Authority Acts | `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B (AL:2 standing pauses, carried through AL:3/AL:5; reconciliation subsumed by CC-6 = SATISFIED at programme closure) |

## Stream F — ALPHA-DEMO Successor Concerns

| ID | Type | Description | Destination | Underlying record |
|---|---|---|---|---|
| FC-1 | FC | Lattice evolution | Future Lattice Programme | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 (FC-1…FC-9 adopted by AD-ALPHA-DEMO-PROGRAMME-REVIEW-01 §7/§11) |
| FC-2 | FC | External delivery pathway | Product Strategy | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-3 | FC | Presence expansion | Presence Roadmap | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-4 | FC | Developer experience maturation | DX Programme | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-5 | FC | ECOS reactivation planning | ECOS Authority | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 (ECOS remains OPEN · DORMANT; no DORMANT → ACTIVE edge) |
| FC-6 | FC | Deferred debt stream A | Future Concerns Review | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-7 | FC | Deferred debt stream B | Future Concerns Review | ALPHA-DEMO-PROGRAMME-REVIEW.md §7 |
| FC-8 | FC | OI-2 hygiene items | Governance Review | ALPHA-DEMO-PROGRAMME-REVIEW.md (open-item register) |
| FC-9 | FC | OI-3 hygiene items | Governance Review | ALPHA-DEMO-PROGRAMME-REVIEW.md (open-item register) |

---

## Stream G — CHORAIS-MVP-ER-01 Inheritance (added by authority act, 2026-12-13)

> **Provenance note:** unlike Streams A–F (concerns inherited from CLOSED programmes),
> this stream records deferred residual concerns from the **ACTIVE** programme
> CHORAIS-MVP-ER-01, entered by authority act
> `AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01`
> (§5/§6, D-8) per change rule 2. Underlying record wins on contradiction. Recorded
> concerns are catalogue positions only — no implementation authority is conferred.
> The retaining workstream's pre-closure corrective gates (RC-WS4-2, RC-WS4-3) are
> deliberately **not** entered here: they remain owned by CHORAIS-MVP-ER-01 / WS-4
> and shall not be transferred to a future programme merely to permit closure.

| ID | Type | Origin | Description | Priority | Destination | Underlying record |
|---|---|---|---|---|---|---|
| RC-WS4-1 | FC | CHORAIS-MVP-ER-01 / WS-4 | Deterministic qualifier authoring — `> deterministic` cannot be combined with `> parallel` on one stage; deterministic join evidence is default-produced, not authored | Low | Chorais language/contract evolution; ECOS-J consultation where execution-contract formalisation is affected | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (RC-WS4-1) |
| RC-WS4-4 | FC | CHORAIS-MVP-ER-01 / WS-4 | Concurrency entry-point parity — WS-4 concurrency is R4 RUNTIME-REALISED; equivalent execution through the five accepted CLI/HTTP entry points is undemonstrated; blocks any R5 concurrency claim | Medium | CHORAIS-MVP-ER-01 / dedicated R5 validation successor (WS-1 Phase-5 precedent) | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (RC-WS4-4) |
| RC-WS4-5 | FC | CHORAIS-MVP-ER-01 / WS-4 | Concurrent replay golden digests — join-level replay demonstrated via execution evidence; dedicated concurrent-replay golden-digest preservation population not established | Low | Chorais runtime replay/conformance successor (consult existing RC lineage; do not reopen automatically) | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (RC-WS4-5) |
| RC-WS4-6 | FC | CHORAIS-MVP-ER-01 / WS-4 | Level-S timeout authoring — runtime consumes coordination-scope timeouts for Level-S joins (RC-WS4-3 evidence, payload-injected) but Chord cannot author a timeout on `> wait` / `> aggregate` (`ScenaWaitQualifier`/`ScenaAggregateQualifier` carry no `TimeoutClause`; Level-I `> parallel timeout …` can). Language-authorability gap; NOT a WS-4 closure prerequisite (explicit Authority direction) | **High (PRIORITISED)** | Chorais language evolution — strongest candidate for a future narrow Chord language commission | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (RC-WS4-6) |
| RC-FCP-1 | FC | CHORAIS-MVP-ER-01 / Fixture Corpus Commission | Level-S strategy authorability — FIRST/ANY/QUORUM join strategies are runtime-realised (WS-4, R4) and authorable at Level-I (`> parallel strategy …`) but Chord cannot author a strategy qualifier on `> wait` / `> aggregate` (same qualifier surface as RC-WS4-6's timeout clause). Entered by authority act AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 §7 (limitation L-4); catalogue position only, no implementation authority conferred. **Split disposition (2026-12-14):** RC-FCP-1A (aggregate strategy authorability) consumed by AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01 — closure eligible upon Authority acceptance of that package; RC-FCP-1B (named-subset relaxed joins) remains deferred with scope evidence recorded (no expected-participant-set contract, D3 §4 binding) | Low | Chorais language evolution (consider alongside RC-WS4-1) | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md` |
| C-8a | FC | CHORAIS-MVP-ER-01 / RC-FCP-1 Aggregate-Strategy Commission (D8) | Unresolved interpolation — an authored `${name}`-class reference that resolves against nothing is carried into the runtime as literal text with no diagnostic (WS-1 finding 2a inherited; AB-09 pin). WS-3 mandatory design + acceptance obligation (WS3-C8A-01..06): resolution contract, binding environment, precedence, missing-reference behaviour, type preservation, attribution, provenance, replay. Intentional literal-string behaviour must remain available. Entered by authority act AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01 §6.1; catalogue position only, no implementation authority conferred; WS-3 remains unopened | High (REQUIRED FOR WS-3) | CHORAIS-MVP-ER-01 / WS-3 Data Flow, Interpolation and Memory | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D5-C8A-WS3-ROUTING-RECORD.md` |
| C-8b | FC | CHORAIS-MVP-ER-01 / RC-FCP-1 Aggregate-Strategy Commission (D8) | Participant-result accessibility — deferred and merged participant results land in `RuntimeState.accumulated_outputs` under `stage:<id>` keys (attributed, merge-ordered) but no Chord authoring surface can reference them from an aggregate body. WS-3 mandatory design + acceptance obligation (WS3-C8B-01..10): canonical result-binding contract, participant-qualified access, selected-result access under ANY/FIRST/QUORUM, failed/refused treatment, late-result exclusion, ambiguity handling, provenance, cross-stage propagation. Entered by authority act AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01 §6.2; catalogue position only, no implementation authority conferred; WS-3 remains unopened | High (REQUIRED FOR WS-3) | CHORAIS-MVP-ER-01 / WS-3 Data Flow, Interpolation and Memory | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D6-C8B-WS3-ROUTING-RECORD.md` |
| C-7b | FC | CHORAIS-MVP-ER-01 / C-7a aggregate-strategy corrective commission (D7 §5 / D16 — "observable but not enforced") | No expected-participant-set contract — an ambient deferred participant is attributed in join evidence but cannot be validated against an authored expectation; no such contract exists in the language/runtime. Bound to RC-FCP-1B (the expected-participant-set contract is precisely the gap named-subset relaxed joins would need); reconsideration triggers: any participant-scope or named-subset semantics proposal; WS-5 dependency review. **Narrow currency correction (2026-12-14):** C-7b routing language in the C7A closure instruments said "FCQR Stream G" but no dedicated row existed (identified by AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01 D5 §2.1); this row is the Authority-directed correction (AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01 §7.3) — original routing (FCQR Stream G → coordination-contract evolution) preserved; no equivalent row existed beforehand; no closed concern reopened | Not recorded (no High tag, unlike C-8a/C-8b) | FCQR Stream G → coordination-contract evolution | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D7-CONSOLIDATED-FUTURE-CONCERN-LEDGER.md` (C-7b entry); `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01.md` (closure table) |
| RC-WS3D-1 | FC | CHORAIS-MVP-ER-01 / WS3-D Completion Hardening ADDENDUM WS3-D-H1 (2026-12-15); currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | Execution checkpointing, rehydration and failure recovery — no execution-level suspension, checkpoint or rehydration machinery exists in the canonical runtime. Architectural basis ratified: CAND-0162 RATIFIED WITH CONDITIONS and promoted as ADR-0162 (stage-boundary checkpointing adopted, D-1..D-7 binding; execution-private durable Provider-Memory-backed persistence; ExecutionIdentity wiring with fresh run_id and recovery lineage; dual-mechanism side-effect protection with conditions; governance reauthorisation and cumulative-budget reconciliation mandatory); concurrent recovery excluded from minimum viability (D-5, fail-closed); all REC-01..REC-14 / REC-G1..G12 capabilities specified, NOT demonstrated | HIGH | Chorais Runtime Resilience successor tranche (ADOPTED per ratification disposition D-7 — NOT opened; identifier, scope and schedule require separate Authority commissioning; SHALL NOT be absorbed into WS3-D, WS-5, WS-6 or ECOS-J) | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-24 + CAND-0162 ratification addendum); `docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md`; `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01.md` |
| RC-WS3C-2 | FC | CHORAIS-MVP-ER-01 / WS3-C acceptance disposition §4 (`AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01`, 2026-12-14); currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | Quoted filter arguments not authorable in Chord string literals — an embedded `"` terminates the string literal, so argument-carrying filter chains cannot be round-tripped from Chord source; runtime chains are provenance-correct for authorable chains (R4) but authoring carriage for quoted arguments is not round-trippable. A separate read-only language assessment is directed (escaping support, alternative literal forms, parser/AST representation, round-trip fidelity, grammar blast radius); any language change separately commissioned (G4-first amendment, EBNF equivalence, AST preservation, parser-regression controls); **no grammar change authorised by the routing dispositions** | Not recorded (does not block WS-3 closure) | Chord language evolution — same destination family as RC-WS4-1 (by-reference, no duplication; ECOS-J consultation where execution-contract formalisation is affected) | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-22); `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01.md` |
| RC-WS3C-3 | FC | CHORAIS-MVP-ER-01 / WS3-C acceptance disposition §5 (2026-12-14; Executor drift decision 2026-12-14 — 39 failures + 1 error outside the WS3-C unit-regression scope accepted as drift); currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | Legacy non-unit test population accepted as drift pending a narrowly scoped post-WS-3 triage: reproduce or explicitly classify all 40 outcomes, deduplicate root causes, compare against the accepted baseline, distinguish genuine defects from obsolete tests, assign an authoritative owner, recommend FIX / RE-TARGET / RETAIN / RETIRE, and preserve the green unit-regression population without weakening tests solely to obtain passing results. Triage-matrix routing: plugin identity/admission failures → RC-I11-1/RC-P4-1 (ECOS-J); tool execution failures → WS-2; HITL-3 historical tests → Authority-reserved (RETAIN / RE-TARGET / RETIRE); legacy interpolation registry code (`chord/ir/filter_evaluator.py`, `chord/ir/interpolation_validator.py`) → HITL-3 retirement review, assessment only, no removal authorised. Includes the ledgered golden-fingerprint/registry population (`tests/verification/test_registry_golden.py::test_persona_short_and_namespaced_forms_resolve_to_same_identity`) | Not recorded (does not block WS-3 closure; universal remediation not a prerequisite) | Post-WS-3 maintenance triage — itemised test-estate obligation, NOT automatically an ECOS-J implementation concern | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-23); `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01.md` |
| RC-SUTARTI-1 | FC | CHORAIS-MVP-ER-01 / WS3-D hardening acceptance and CLI ratification Document 1 §3 Q6 (2026-12-15; originated H3-D7 CLI alignment assessment); currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | Sutarti CLI output-option alignment deferred from the WS3-D CLI ratification — five-point scope: (1) remote composition-status propagation to the CLI presentation boundary; (2) genuine YAML output support or explicit unsupported-format refusal; (3) explicit format-failure behaviour (no silent substitution); (4) output-option consistency with the ratified canonical `--output text|json|yaml` vocabulary where the command produces composition results; (5) exit-code correctness for error, refusal and output-failure statuses. `sutarti exec` remains outside the ratified Q1/Q2 canonical surfaces; no Sutarti surface modified. Acceptance when opened: CLI-PARITY-01..08 families applied to `sutarti exec` where execution-equivalent; CP-06/CP-07/CP-10 negative-path equivalents; existing sutarti communication goldens green | MEDIUM (deferred; not blocking WS-3 closure) | Sutarti transport successor commission or a CLI-alignment successor addendum (to be reconciled with the authoritative Fugue future-concern register by the destination-establishing authority act) | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-25); `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01.md` |
| RC-CLI-A16-1 | FC | CHORAIS-MVP-ER-01 / WS3-D H4 CLI alignment implementation (H4-D12 CLI-A matrix, 2026-12-15); accepted WITH RESIDUAL CONCERNS by AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01 §2/§6; currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | H4 CLI-A16 residual — "Help text accurately describes implemented behaviour" classified PASS WITH RESIDUALS in H4-D12 and NOT promoted to PASS (H4 disposition §6 acceptance boundary): R1 `chorais/cli/argparse_utils.py` L60–70 unsupported `CHORAIS_OUTPUT_FORMAT` env-var precedence claim (surface outside the H4 permitted schedule); R2 `chord/cli.py` L51 stale env-var claim (XM8-pinned surface); R4 snapshot Row 2 (`chorais/runtime/cli_lsp_schema_snapshot.json`) awaits Authority ratification as a ledgered attribution; R3 wider formatter population (H4-D5 §4) unclassified. Documentation-level only — does NOT affect output correctness, governance refusal, type preservation, CLI compatibility or exit-code integrity (CP parity 18, SP-H4 6, fail-explicit negatives, unit regression 10,541/12/0 green in those five areas). Final-resolution tests: R1/R2 CLI help-text assertion tests asserting `--help` output contains no `CHORAIS_OUTPUT_FORMAT` precedence claim; R4 XM8 lockdown recomputation with Row 2 carried as a ratified attribution row; R3 per-formatter negative-path format tests for each newly classified formatter | MEDIUM (bounded, explicitly owned concern; not blocking WS-3 closure on behavioural grounds) | CLI maintenance successor — R1/R2 separate narrow help-text correction approval or explicit accepted-stale disposition; R3 future formatter-classification commission; R4 snapshot Row 2 ratification reserved to the final WS-3 consolidated XM8 preservation act | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-26); H4-D12/H4-D6/H4-D5 in `../../work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/`; `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01.md` |
| RC-I11-1 | FC | CHORAIS-MVP-ER-01 / WS-1 I-11 loader acceptance §4 (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01`, 2026-12-12), finding DG-I11-1; reaffirmed by AUTHORITY-CHORAIS-MVP-ER-01-WORKSTREAM-SEQUENCING-REALIGNMENT-01 (2026-12-14); currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | Admitted plugin identity collision — the provider registration mechanism permits two admitted entry points with the same name to overwrite one another through last-wins behaviour; one of two System Probe R5 qualifications carried from closed WS-1. Preferred future behaviour: explicit collision refusal (determination reserved to the successor commission); obligations: System Probe uses collision-free identities; registry precedence contracts preserved | Not recorded | ECOS-J Plugin Formalisation, or a separately authorised corrective commission | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-01); `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01.md` |
| RC-P4-1 | FC | CHORAIS-MVP-ER-01 / WS-1 Phase 4 acceptance §5.5/§7 (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01`, 2026-12-12); reaffirmed 2026-12-14 ("RC-P4-1 → ECOS-J"); currency-recorded by AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01 (2026-12-15) | Admission-refusal reason not carried into the canonical Chord-visible error (carries RC-I11-2-Q1: admission-level refusal reasons, including version mismatch, not always surfaced); second System Probe R5 qualification carried from closed WS-1. Fail-closed admission behaviour remains valid and accepted; no change to the bridge's empty-provider behaviour authorised | Not recorded | ECOS-J Plugin Formalisation or a separately authorised bridge-diagnostic activity | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-02); `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01.md` |
| RC-WS5A-TOOL-BINDING-01 | FC | CHORAIS-MVP-ER-01 / WS5-A SF-3(b) corrective completion tool-layer impossibility finding (`WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md` §9, 2026-12-15); registration AUTHORISED by AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01 §2 (2026-12-15) | Persona and Tool Co-execution Through Canonical Chord Provider Binding — within the current frozen provider/tool contracts no literal-CLI Chord composition can execute both a governed persona stage and a successful downstream tool stage: three fixed provider-registry identities (`provider.default`/`provider.disabled`/`provider.embedding-only`, `provider_backed_tools.py` L681–703); `mapKey : IDENTIFIER | PERSONA | CLUSTER` grammar limitation (`Chord.g4` L956–961); fifteen fixed `_TOOL_CAPABILITY_IDS` with KeyError on unknown ids (`provider_binding_v1.py` L9–25, L203–207); `bind_target` `_unbound_target` fallback → `runtime.tool.provider_not_found`; `IntrinsicToolExecutor` unwired in `run_chord.py`; EBC-1B validates authored provider selection only when the registry is non-empty. Affects NO WS5-A COR gate, SF4 result or PA-16 (accepted downstream consumer is a persona stage); bounds future multi-capability R5 claims. Reconsideration trigger: commissioning of a multi-capability Chord pathway requiring both persona and tool stages. Closure requirement: canonical composition executing both a governed persona stage and a successful tool stage without weakening EBC-1B or changing frozen contracts without Authority. OPEN, DEFERRED; NO tool-layer implementation authorised; not absorbed into RC-WS5A-P-1..4 | MEDIUM (deferred; does not affect WS5-A acceptance) | Existing provider-binding and frozen-contract governance owner — affected surfaces are XM8-pinned frozen API/vocabulary surfaces (WS-1 consolidated re-freeze request §4) under the CHORAIS-MVP-ER-01 Authority and XM8 governance; no separately established successor owner found in Fugue (2026-12-15 verification); final owner designation remains with the destination-establishing Authority act | `../../state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-27); `../../state/CHORAIS-MVP-ER/WS5A-SF3B-CORRECTIVE-COMPLETION-COR01-COR18-01.md` §9; `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01.md` |

---

## Initial Priority Queue (AD-FCQR-OPEN-01)

| Priority | Items |
|---|---|
| **P1** | DA-FC-17 (XM8 re-freeze) · DA-FC-14 (runtime recursion defect) · DA-FC-15 (networked demonstration scenario) |
| **P2** | Distributed Runtime (DA-FC-03) · MeshPropagation (DA-FC-04) · Chaos (AD-FC-01) · Stress (AD-FC-02) · CAND-0146 (DA-FC-18) |
| **P3** | Authority Calls (Stream C OQs) · Housekeeping (DA-FC-08 + FC-8/FC-9) · Narrative Monitoring (DA-FC-16) |

## Disposition Log

Dispositions are recorded here — never silently removed from the streams.

| Date | Item | Disposition | Authority | Citation |
|---|---|---|---|---|
| 2026-11-25 | DA-FC-13 | **CLOSED** — OP-10/US-04 closure confirmation granted on citation; substantive verification already supplied by AL5-WP2 R-06 (tagline live re-verification, AD-AL5-WP2-REVIEW-01 AC-7); removed from future FCQR review cycles | AD-FCQR-1-REVIEW-01 §4/§6/§9; **re-affirmed by AD-GOVERNANCE-BATCH-01** | `AUTHORITY-AD-FCQR-1-REVIEW-01.md`; `AUTHORITY-AD-GOVERNANCE-BATCH-01.md` (this directory) |
| 2026-11-25 | DA-FC-17 | **CLOSED** — Outcome A REFREEZE NOW executed: 92 files re-pinned, 5 deleted-pinned entries pruned with recorded reasons, membership 403 → 398, post-freeze lockdown green (3 passed, 404 subtests); XM8 authoritative | AD-XM8-REFREEZE-01; XM8-REFREEZE-REVIEW-01 | `XM8-REFREEZE-EXECUTION-01.md`; `AUTHORITY-AD-XM8-REFREEZE-01.md` (this directory); evidence `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/` |
| 2026-11-25 | GOV-DEBT-1 | **ESTABLISHED** — Governance Debt Board bundle created for DA-FC-08 · DA-FC-09 · DA-FC-10 · DA-FC-11 · DA-FC-12 · FC-8 · FC-9 (Stream C residuals assessed together at a future Governance Debt Review, not individually) | AD-GOVERNANCE-BATCH-01 | `AUTHORITY-AD-GOVERNANCE-BATCH-01.md` (this directory) |
| 2026-11-25 | DA-FC-17 | **CLOSED (formalised)** — `CLOSING` posture of AD-XM8-REFREEZE-01 §3 resolved to CLOSED; closure preconditions (freeze completed, validation passed, execution recorded) verified on evidence | AUTHORITY-AD-XM8-REFREEZE-CLOSE-01 (under FCQR-REFRESH-01) | `AUTHORITY-AD-XM8-REFREEZE-CLOSE-01.md` (verbatim receipt; supersedes executor draft by citation); `FCQR-REFRESH-01.md`; `FCQR-CURRENT-STATE.md` (this directory) |
| 2026-12-14 | C-7a | **RESOLVED (implementation complete, closure Authority-reserved)** — `> aggregate strategy named` silent success eliminated: the composition is refused loudly at the runtime flush locus (`runtime.join.aggregate_named_strategy_unsupported`) before any participant execution, timeout resolution or coordinator dispatch; wait NAMED semantics (D3 §4) and ALL/FIRST/ANY/quorum_n preserved; C7A-01..14 acceptance family green; coordinator untouched (pinned). Executor does NOT self-certify closure; Authority acceptance required | AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01 (figurativelycthulhu) | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/` (D1–D11); `FCQR-CURRENT-STATE.md` addendum (this directory) |
| 2026-12-14 | C-7a | **CLOSED** — Authority accepted D1–D11 and determined the C-7a semantic-integrity defect corrected and CLOSED: `> aggregate strategy named` without an authoritative non-empty required-participant set is REJECTED-LOUD before participant execution; no aggregate-body execution; attributable, deterministic, replay-stable diagnostic; ALL/FIRST/ANY/QUORUM and wait NAMED (D3 §4) preserved; `chorais/runtime/runtime_loop.py` digest (`0b4dacd9…`, C-7a D9) supersedes the earlier aggregate-strategy digest in the pending XM8 re-freeze population; C-7b/C-8a/C-8b/RC-FCP-1B remain OPEN and unaffected | AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01 (figurativelycthulhu) | `../../history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01.md` (verbatim record); D-REQ-1 and RC-FCP-1A preservation status per that instrument |
| 2026-12-14 | D-REQ-1 / XM8 six-entry re-freeze | **ISSUED; EXECUTION STOPPED AT §4.3 — RETURNED TO AUTHORITY** — Six-entry re-freeze act (Population A: A1–A4 aggregate-strategy + C-7a surfaces; Population B: B1–B2 D-REQ-1 golden fixtures) pre-execution checklist §4.1/§4.2 fully passed (all six on-disk digests verified; membership 397; pre-edit manifest digest `c29c6aeb…`); §4.3 blocked by two pre-existing, separately attributed findings: (1) legacy dark-pipeline test subfail on `validation_error.chord` (`ChordScenaValidationError` expected vs `ChordIRError` raised via `run_chord_source`; introduced exactly at the authorised fixture re-authoring `12ae3728`; L-2 seam — sanity classifies the condition at validation layer, dark ingestion at IR layer); (2) long-standing golden artifact fingerprint-pin drift (`golden_artifact_fingerprints.json`, fails since `c725cceb`). Both require corrective surfaces outside the six-entry scope; proposed smallest dispositions recorded; **no manifest modification performed**; D-REQ-1 remains OPEN | AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01 §4.3/§8 (figurativelycthulhu) | `../../work/AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01/D1-STOP-AND-RETURN-RECORD.md`; programme-history verbatim record (this date) |
| 2026-12-15 | D-REQ-1 | **SATISFIED AND ADMINISTRATIVELY CLOSED** — the accepted WS-3 consolidated re-freeze re-pinned both D-REQ-1 golden fixtures (B1 `ir_error.chord` → `89c15117…`, B2 `validation_error.chord` → `583ab009…`) and the fingerprint file (→ `9f26bc98…`), verbatim-superseding the six-entry act's §4.3 stop (supersession note 1); live lockdown verified zero-drift at manifest digest `0cb17142…` (398 members); closure recording per AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 §6.2/§6.3 (D-5/D-6); no fixture modification, no re-pin, no manifest change, no historical OPEN entry rewritten; closure record `.fugue/state/CHORAIS-MVP-ER/D-REQ-1-CLOSURE-RECORD-01.md` | AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 §6 (figurativelycthulhu) | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01.md` (verbatim record); `.fugue/state/CHORAIS-MVP-ER/D-REQ-1-CLOSURE-RECORD-01.md`; `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` gate record |

## Successor Initiatives (SI) — recognised at FCQR-1

Valid successor groupings recognised by AD-FCQR-1-REVIEW-01 §5 (F-3). Scope
as determined; commissioning each initiative remains a separate authority act.

| ID | Initiative | Scope (determined) | Source grouping |
|---|---|---|---|
| SI-1 | Distributed Runtime | DA-FC-03 · DA-FC-04 · A2 | G-1 |
| SI-2 | Demonstration Evolution | DA-FC-15 · R-11 · R-12 | G-2 |
| SI-3 | Governance Debt | DA-FC-08 · DA-FC-09 · DA-FC-10 · DA-FC-11 · DA-FC-12 · FC-8 · FC-9 | G-3 |
| SI-4 | DX Evolution | AD-FC-01 · AD-FC-02 · FC-4 | G-6 |

Also determined (F-4/F-5): **G-5 Lattice Evolution = Roadmap Candidate** (not an
active programme); **G-7 ECOS Reactivation = INVALID AS WORK GROUPING** until a
future authority act explicitly consumes the dormancy record.

## Register Summary

```text
Streams:        A–F (6)
Items:          31 numbered + §B-1..9 constraint family
                (29 OPEN · 2 CLOSED — DA-FC-13, DA-FC-17, 2026-11-25)
Class mix:      FC 19 · OQ 3 OPEN (1 CLOSED) · TD 3 · EX 3 OPEN
                (1 CLOSED) (+ §B family)
Highest:        DA-FC-14 (_error_payload recursion defect) — highest-ranked
                active concern upon DA-FC-17 closure (AD-XM8-REFREEZE-01 §6)
Governance:     GOV-DEBT-1 bundle established (AD-GOVERNANCE-BATCH-01);
                register current as of FCQR-REFRESH-01 (2026-11-25)
                — see `FCQR-CURRENT-STATE.md`
Successor rule: successor programme work draws from this register;
                ALPHA-DEMO and DEMO-ALIGNMENT shall not be reopened
```

## FCQR-1 Cycle Record (COMPLETE)

Cycle FCQR-1 closed by **AD-FCQR-1-REVIEW-01** (2026-11-25; verbatim receipt:
`AUTHORITY-AD-FCQR-1-REVIEW-01.md`; review deliverable:
`FCQR-1-PRIORITISATION-REVIEW.md`):

```text
FCQR-1                       = COMPLETE
Priority 0                   = DA-FC-17 (XM8 re-freeze) — next authority action
Priority 1 (adopted, sequenced) = 1 DA-FC-17 · 2 DA-FC-13 · 3 DA-FC-14 ·
                                  4 DA-FC-18 · 5 DA-FC-15 package
Successor groupings          = APPROVED (SI-1..SI-4; G-5 roadmap candidate;
                                  G-7 invalid as work grouping)
DA-FC-13                     = CLOSED (AL5-WP2 R-06 citation)
Stream C residual            = DA-FC-09/10/11/12 remain OPEN pending a
                                  future Governance Debt review
Roadmap (amended, adopted)   = Near: XM8 re-freeze · runtime hardening ·
                                  CAND-0146 promotion · networked demo package
                                  Mid: distributed runtime · governance debt ·
                                  presence expansion
                                  Long: lattice evolution · DX evolution ·
                                  ECOS planning
Authority direction          = prepare XM8-REFREEZE-REVIEW-01; no other
                                  concern supersedes it
```

## FCQR Opening Cycle Record (COMPLETE — RATIFIED)

The establishment phase of this register is complete and **ratified by
the Authority** (AD-FCQR-CYCLE-CLOSE-01, verbatim receipt:
`AUTHORITY-AD-FCQR-CYCLE-CLOSE-01.md`, EFFECTUAL 2026-11-25 — the
executor-prepared act committed at `8cd5654b` is superseded by
citation):

```text
FCQR Opening / FCQR-1 / XM8 Re-Freeze Stream / FCQR Refresh
    = COMPLETE · HISTORICAL (cited, never deleted)
FCQR = OPEN · ACTIVE · AUTHORITATIVE (the register itself is not closed)
Open programmes:  ADR-GOV (OPEN · DORMANT) · ECOS (OPEN · DORMANT)
Active programmes / tranches / work packages: NONE
Registry-Architecture readiness: READY (no governance blocker;
    opening remains a separate authority act)
```

Cycle review: `FCQR-REFRESH-01-REVIEW.md` (ACCEPTED).

## Adjacent Records (not register items)

- **DX future concerns** (`.fugue/future/dx/`) — `DX-FC-CHAOS-01` and
  `DX-FC-STRESS-01` are the detailed records behind register items
  AD-FC-01/AD-FC-02; `DX-FC-ABYSS-001` remains an independent DX concern
  (ECOS-E lineage, not absorbed by this register).
- **Strategic-Review evidence registers** (`.fugue/future/README.md`,
  `future-concern-register.md`, ED-*) — conditional constitutional-evidence
  consumption guidance from the closed Strategic Review Programme; a
  separate record family, not superseded by the FCQR.
- **Current-state position receipt** (`FCQR-CURRENT-STATE-AUTHORITY-RECEIPT.md`,
  2026-11-25) — authority current-state report filed verbatim with executor
  verification. Notes: ADR-GOV and ECOS remain **OPEN · DORMANT** (dormancy
  markers authoritative); report's REGISTRY-ARCHITECTURE-01 / ECOS-planning
  next-step recommendation is recorded, not adopted — queued events
  (FCQR Refresh Review → GOV-DEBT-1 → DA-FC-14) stand.

---

**XM8 Re-Freeze Event Record (2026-11-25):** P0 concern DA-FC-17 executed
to closure — review (`XM8-REFREEZE-REVIEW.md`), determination
(`AUTHORITY-AD-XM8-REFREEZE-01.md`), execution record
(`XM8-REFREEZE-EXECUTION-01.md`), evidence
(`tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/`). The authoritative
frozen digest is now `c9561e0689b82006fadd70ec863b4a8bf1117c7158444e64d75690e9fead8893`;
all governance records citing `72586f2b…8c6` are superseded by citation.

**FCQR-REFRESH-01 Record (2026-11-25):** register refreshed following
FCQR-1 and the XM8 re-freeze cycle — DA-FC-17 closure formalised
(`AUTHORITY-AD-XM8-REFREEZE-CLOSE-01.md`), active ordering confirmed
(DA-FC-14 highest), successor initiatives SI-1..SI-4 validated with no
disposition changes. Current-state briefing:
`FCQR-CURRENT-STATE.md`.

**ECOS-F:8 Tranche-Closure Forwarding Record (2026-11-27):** eight
records enter — **FCQR-8-01 .. FCQR-8-08** — forwarded from the
ECOS-F:8:V-01 Independent Validation MAJOR challenges (VL-9..VL-12,
VL-20..VL-23) by the closing authority act
**AUTHORITY-ECOS-F-8-TRANCHE-CLOSURE-REVIEW-01 §5** (ECOS-F:8
CLOSED · COMPLETE · VALIDATED the same day; forwarding does not
reopen the tranche, create tranche debt, create closure blockers or
alter the validation outcome). Destinations: FCQR-8-01/02/07 →
POST-1.0 (Replay / Certification / Security Assurance Programmes);
FCQR-8-03 → ECOS-F:9 (Future Provider Evolution); FCQR-8-04 → DX;
FCQR-8-05/08 → RC; FCQR-8-06 → GOV. Underlying record (authoritative
for all eight): `FCQR-8-ECOS-F-8-FORWARDING.md` (this directory).
Disposition authority rests with the named successor authorities.

**ECOS-F:9 Tranche-Closure Forwarding Record (2026-11-30):** four
records enter — **FCQR-9-01 .. FCQR-9-04** — forwarded from the
ECOS-F:9 accepted observation estate (the :9:V-01 validation
observations O-1..O-4, none a blocker) by the closing authority act
**AUTHORITY-ECOS-F-9-TRANCHE-CLOSURE-REVIEW-01 §4** (ECOS-F:9
CLOSED · COMPLETE · VALIDATED · M-7 ACHIEVED the same day; forwarding
does not reopen the tranche, create tranche debt, create closure
blockers or alter the validation outcome). Destinations: FCQR-9-01 →
POST-1.0 (Assurance Programme — Digest-Depth Assurance, VL-10 /
FCQR-8-02 lineage); FCQR-9-02 → RC (Lifecycle Assurance — Degenerate
Monotonic Reconstruction Hardening); FCQR-9-03 → GOV (Documentation
Governance — Historical Documentation Observation); FCQR-9-04 →
POST-1.0 (Replay Assurance — Additional Replay Digest Reference).
Underlying record (authoritative for all four):
`FCQR-9-ECOS-F-9-FORWARDING.md` (this directory). Disposition
authority rests with the named successor authorities.

**NEXT AUTHORITY EVENT:** REGISTRY-ARCHITECTURE-01 (or an explicit
alternative authority opening act) — readiness READY, no blocker
(ratified AD-FCQR-CYCLE-CLOSE-01) → queued P1 concerns:
GOV-DEBT-1 REVIEW → DA-FC-14
*(Standing recommendation on file, unadopted: REGISTRY-ARCHITECTURE-01
or ECOS planning — see FCQR-CURRENT-STATE-AUTHORITY-RECEIPT.md V-2.)*

*End of register.*
