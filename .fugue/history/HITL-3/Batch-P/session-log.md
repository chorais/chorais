# HITL-3 Batch P — Governed Cluster Capability Completion — Session Log

**Session ID:** HITL-3-BATCH-P-GOVERNED-CLUSTER-CAPABILITY-COMPLETION
**Date of opening:** 2026-10-12
**Mode:** HITL-3 (Governance + Cluster Capability)
**Status:** 🟢 ACTIVE (2026-10-12, per system clock) — tranche opened via Fugue Tranche Open v1.3 under Fugue Governance Core v1.0; charter evaluation of CS1–CS5 executed at Work Session 1 (`CHARTER_EVALUATION.md` — READY WITH RECORDED RISKS); P1 executed under P-R1 (§7) and accepted, with the xm8 surfaced-residual posture, under P-R3 (§8); P2 (provider-backed governed cluster path) commenced under P-R3, executed under the P-R4 design rulings D1/D2 with the live provider crossing passed, and accepted under P-R5 — P2 COMPLETE (§9); the xm8 lockdown manifest is not to be re-frozen during P3/P4 — manifest review, correction, and re-freeze are scheduled as a late-stage provenance activity immediately prior to reconciliation; P3 (CLI persistence, trace retrieval, verbose/debug characterisation) commenced under P-R5 and executed under the P-R6 design rulings D3–D6 plus the Additional Constraint — per-run trace artefact persisted by default (outputs/traces/) with the --trace-out override, trace-hash-driven `cognition trace` retrieval re-verifying both trace-hash ↔ trace-content chains from stored content, and the verbose/debug half resolved evidentially (the A3.3 bound not exercised) (§9.2) — accepted under P-R7 with the outputs/traces/ default runtime-evidence location accepted, disposition P3 COMPLETE (§10.1); P4 (packaging and installed reachability) commenced under P-R7 and executed — packaging gap closed (`cognition*` included; offline-built wheel carries cognition/ with the declared console scripts) and installed reachability evidenced (installed `chorais cognition run` governed cluster execution + both-hash `cognition trace` retrieval from a non-repository cwd, cwd-rooted evidence store) (§10.2) — acceptance of the P4 record awaits a tech-lead ruling; standing pause "no ADR-RX-01 implementation" in force (not lifted); P-S1/P-S2 authority is bounded to Batch P and expires with Batch P closure; P4.5 (HITL-3 Chord Reference Corpus) was received as a tech-lead-directed addition between P4 and P5 (P-R8 — received without a signature block, captured verbatim with that fact at §11.1) and executed under its own bounds — five tranche-representative fixtures for Batches L/M/N/O/P under tests/fixtures/hitl_3/reference_corpus/ with enforceable provenance invariants, corpus suite green (5 passed, 25 subtests passed), regression slice unchanged (132 passed, 1 skipped), xm8 mismatch membership unchanged (§11.2); the fixture sanity gate `chord-sanity tests/` re-verified 82/82 (M.1 baseline 77/77 + 5 corpus fixtures) after a reported batch_p fixture chord-sanity failure proved non-reproducible on the recorded final fixture state (§11.2); P4 and P4.5 records accepted by P-R9 (§12.1) — P4 COMPLETE, the HITL-3 Chord Reference Corpus accepted as a standing regression corpus with the grammar-surface finding accepted as a corpus-correction event; P5 (Batch P capability assessment) commenced under P-R9 and executed — evidence re-verification captures on the recorded lineage (corpus suite re-verified 5 passed/25 subtests; the recorded 133-item regression slice re-captured 132 passed, 1 skipped after a recorded first-capture correction; xm8 residual posture byte-identical to P4, membership diff-verified unchanged) and the C8-pattern assessment produced at `BATCH_P_CAPABILITY_ASSESSMENT.md` — PC1–PC4 evidenced, PC5 this record, PC6 execution-side honoured with reconciliation-side acts pending by design, PC7 not yet due (§12.2; `CHARTER_EVALUATION.md` §22) — accepted by P-R10 (§13.1); P6 (Legacy Governance-Field Census, SHOULD — absorbed per A3.5/P-S3) commenced under P-R10 ("Authorise P6.") and executed read-only — the repo-wide census resolved the Batch-N N2 §7 L215/§9 R3 UNKNOWN (no production surface emits legacy governance-family fields onto any payload reaching the canonical-only gates; enforcement lattice verified loud; zero legacy refusals across the recorded P1–P5 corpus; observations recorded, never silent) with the census record at `P6_GOVERNANCE_FIELD_CENSUS.md` and the raw scan capture at `tests/results/HITL-3/Batch-P/p6-governance-field-census-scan.txt` — the census dispositions nothing (§13.2; `CHARTER_EVALUATION.md` §24); P7 (HITL-3 Provenance Freeze) PREPARED under P-R10's direction ("Prepare P7 … as the final execution activity before reconciliation.") — preparation only: the xm8 lockdown manifest (`tests/fixtures/mvp/lockdown_manifest.json`) untouched, the freeze execution (per the P-R5 xm8 Scheduling Decision: review, correction, re-freeze to the final accepted capability state with deterministic hash evidence) awaits a separate recorded commencement authority, and the naming relationship to the P-R5-scheduled "xm8 Manifest Review and Provenance Freeze" is recorded explicitly, never silently equated (§13.3; `P7_PROVENANCE_FREEZE_PREPARATION.md`; `CHARTER_EVALUATION.md` §25); per P-R10 reconciliation shall not commence until P6 and P7 are complete — an ordering gate, not a reconciliation authorisation; reconciliation, ratification, and closure remain later lifecycle stages awaiting their own recorded authority; P-R11 (Work Session 7, received SIGNED; §14.1) accepted the P6 record — P6 COMPLETE, the census record an accepted reconciliation input — and authorised P7 commencement with the manifest-ownership resolved for P7 execution only and the expected-sequence tail extended by ECOS readiness determination; P7 (HITL-3 Provenance Freeze) executed under P-R11's verbatim bounds (§15; `P7_PROVENANCE_FREEZE_RECORD.md`) — the six-entry xm8 pin mismatch re-pinned loudly under authority with before/after manifest digests and the from→to re-pin map captured, correction scope line-diff-verified (exactly the 6 hash pairs plus the `rebaseline` append), the manifest updated rather than replaced with epochs/`locked_surfaces`/membership unchanged (403/403 validated), the execution finding recorded that the lockdown test embeds no hashes (no test edit made), and validation green (xm8 lockdown suite 3 passed/409 subtests post-freeze; the exact 133-item ten-file regression slice 132 passed, 1 skipped; corpus suite 5 passed/25 subtests; deterministic artefact state double-hash verified) — the five required outputs produced with recommendation GREEN (recommendation only), P7 COMPLETE; the P-R10 ordering gate is satisfied for reconciliation to be considered; reconciliation, ratification, closure, and the ECOS readiness determination remain later lifecycle stages awaiting their own recorded authority; P-R12 (§16.1, received SIGNED) accepted the P7 record and the GREEN recommendation as a reconciliation input, ruled the execution phase complete (eight streams accepted by name: P1, P2, P3, P4, P4.5, P5, P6, P7), and authorised Batch P Reconciliation; reconciliation executed under P-R12 + fugue-reconcile (§17) — reconciliation-report.md created with readiness PASS and reconciliation-entry verification green (xm8 lockdown 3 passed/409 subtests; corpus 5 passed/25 subtests), all declared items dispositioned (17 RECORDED · 1 PARTIAL-RECORDED · 0 UNRECORDED · 0 UNDECLARED · 1 DEFERRED, plus the P-R12-directed dispositions: CS5 Closed Not Exercised; P-S4–P-S8 Accepted As Observed with the explicit five-discipline evaluation recorded; xm8 CLOSED resolved-through-P7 with the freeze ratified at frozen digest 72586f2b…8c6; R2/R3 ratified as recorded drift with recorded owners — Batch-M legacy; verification-suite owning authority; census/slice-composition/notation observations closed as recorded; ADR-RX-01 PAUSED-evidenced, never lifted), routing 12 rows with 0 UNKNOWN destinations, no Phase 5 disposition grants required, HITL-3 §3.6 condition 4 satisfied via the ratified-drift branch, ratification-readiness and HITL-3-closure-readiness determined as evidence-prepared, confidence 45 (LOW, decoupled) — Ratification Review, Ratification, Closure, HITL-3 Completion Determination, and ECOS Readiness Determination remain later authority stages; P-R13 (Batch P Ratification Review Authority, received SIGNED; §18.1) accepted the reconciliation record, its verdict (RECONCILIATION COMPLETE / EVIDENCE PREPARED), and the directed dispositions (CS5; P-S4–P-S8; xm8; R2; R3) as recorded and authorised the Batch P Ratification Review; the review executed under P-R13 + the Fugue Governance Core (§18.2; `RATIFICATION_REVIEW_RECORD.md`; `CHARTER_EVALUATION.md` §30/§31) — compliance with recorded authority evaluated per instrument with 0 variance, PC1–PC7 evidence chains verified, closure-readiness evidence complete (HITL-3 §3.6 condition 4 via the ratified-drift branch; the Tier-6 ratification-record.md remains the Ratification act's own required output), review-time xm8 digest verification green (live sha256 = frozen 72586f2b…8c6; `tests/results/HITL-3/Batch-P/ratrev-digest-verification.txt`), recommendation READY FOR RATIFICATION produced (recommendation only), five findings recorded (none creating scope, dispositions, or work), confidence 45 (LOW, decoupled) — Ratification, Closure, HITL-3 Completion Determination, and ECOS Readiness Determination remain later authority stages; P-R14 (Batch P Ratification Authority, received SIGNED; §19.1) accepted the ratification-review record and its four determinations as recorded (compliance COMPLIANT; PC1–PC7 EVIDENCED; closure-input evidence COMPLETE; ratification readiness READY FOR RATIFICATION) and RATIFIED HITL-3 Batch P (Governed Cluster Capability Completion) — the eight execution streams accepted as delivered and reconciled; the residual determinations accepted as recorded (xm8 CLOSED through the P7 Provenance Freeze; R2/R3 RATIFIED AS RECORDED DRIFT; CS5 CLOSED NOT EXERCISED; P-S4–P-S8 ACCEPTED AS OBSERVED; ADR-RX-01 remains paused; no additional disposition created; no reconciliation disposition amended); the Tier-6 ratification-record.md authorised by the ruling and created under its authority (chronology §19.2) — Closure, HITL-3 Completion Determination, and ECOS Readiness Determination remain later authority stages; P-R15 (Batch P Closure Authority, received SIGNED; §20.1) accepted the Batch P Ratification Record as authoritative — no reconciliation disposition amended, no ratification finding amended, no implementation work authorised, no new workstreams created — and authorised Batch P Closure to commence (inputs: charter, capability assessment, provenance freeze record, reconciliation report, ratification review record, ratification record, accepted programme records — no additional evidence gathering unless a contradiction; expected outputs: closure report, closure authority record, final Batch P disposition, updated tranche state, HITL-3 completion-readiness recommendation; objective: determine CLOSED or CLOSED WITH RECORDED VARIANCE from the accepted evidence and ratified record; the HITL-3 Completion Determination and ECOS Readiness Determination remain later authority stages); Batch P CLOSED 2026-10-13 by verbatim P-R15 closure authority (closure-authority-record.md §Closure Decision; chronology §20.2) — final disposition CLOSED, not CLOSED WITH RECORDED VARIANCE (closure-record.md §Final Closure Decision; every residual explicitly dispositioned and ratified; compliance review 0 variance; nothing upgraded); closure executed under fugue-tranche-closure v1.0 — working state preserved verbatim at state/ (five files; the startup-report/initial-decor absences recorded-by-design), successor artefacts produced (SUCCESSOR_INPUTS.md; SUCCESSOR_TRANCHE_CHARTER.md DRAFT/NOT APPROVED), Phase 14 verification 7/7 PASS (TRANCHE_CLOSURE_REPORT.md), tranche-map Batch P marker closed, prior-tranche.md written — the HITL-3 Completion Determination and ECOS Readiness Determination remain subsequent authority stages

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | Batch P |
| Formal name | Governed Cluster Capability Completion |
| Megatranche / Branch | HITL-3 |
| Tech lead | figurativelycthulhu |
| Executor | governance executor agent (this session) |
| Mode | HITL-3 (Governance + Cluster Capability) |
| Record location | conversation_history/HITL-3/Batch-P/ |
| Test results location | tests/results/HITL-3/Batch-P/ |
| Purpose | Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration (Decision 1 objective; charter §3–4). |
| Basis | Batch P Pre-Opening Authority Decisions Decision 1 — approved charter composition: the reviewed successor charter (`conversation_history/HITL-3/Batch-O/SUCCESSOR_TRANCHE_CHARTER.md`) + the approved Formation Review + the ratified/applied roadmap addendum (`conversation_history/RC-Journey/ROADMAP_ADDENDUM_HITL-3_LINEAGE.md`, amendments A1–A8) + the application record (`conversation_history/RC-Journey/ROADMAP_ADDENDUM_APPLICATION_RECORD.md`, 10/10 verified). Charter §3–4 objectives. |
| DECOR anchor | DECOR-X.9.1 — Title: HITL-3 Batch P Governed Cluster Capability Completion (standing anchor ID per Batch L/M/N/O precedent; interview item 8 replaced the proposed parenthetical title). Anchor-ID origin: Branch-0 tranche X.9 enforcement-gate slice — `archive/fugue_docs/session_logs/tranche-X.9/2026-05-29-branch-0-x9-session-log.md` §X.9.1 Implementation Ledger; `chorais/execution/x9_enforcement_contract.py` L1–5 ("X.9.1 canonical enforcement contract"). First DECOR-anchor use: Batch L activation under Batch K ruling K-R4 (4a) — `conversation_history/HITL-3/Batch-L/HITL-3-BATCH-L-SESSION-LOG.md` §1 "Batch L Firsts". |
| Charter provenance | TIER-1 — successor tranche charter generated by the predecessor (Batch O) under the successor-charter-formation procedure, approved with amendments by Decision 1 (`conversation_history/governance/HITL-3_BATCH_P_PRE_OPENING_DECISIONS.md` §1); charter status on disk DRAFT / NOT APPROVED (correct planning-artefact posture; approval external). |
| Lineage | Fifth successor tranche following the Batch K closure chain (K → L → M → N → O → P). |
| Predecessor | Batch O — CLOSED 2026-10-12, RATIFIED 2026-10-12 (`conversation_history/HITL-3/Batch-O/closure-authority-record.md` §Closure Decision verbatim; `ratification-record.md` §Ratification Outcome; `.fugue/state/tranche-map.md` L60–88; `.fugue/state/prior-tranche.md` §Closure Authority, §Final Disposition). |
| Successor batches | TBD by tech lead at closure. |
| Entry baseline | tests/results/HITL-3/inter-tranche/batch-p-entry-baseline/ (ENTRY_BASELINE_RECORD.md + hashed capture artefacts; inter-tranche evidence — cited by path + locator, never copied). |

---

## 2. Governance Rulings (recorded at activation, binding)

| ID | Ruling | Content |
|---|---|---|
| P-S1 | Successor activation + unfencing authority | Successor-bounded activation lift (A1) and unfencing confirmation for the ChorusExecutor C1 act (A3.1), both expiring with Batch P closure. The ADR-RX-01 pause is explicitly not lifted and carries forward. |
| P-S2 | Provider-path certified-surface authority | Provider-path certified-surface behaviour-change authority granted for Batch P scope per charter §6 item 1, expiring with Batch P (A3.2). |
| P-S3 | Residual posture | xm8 lockdown-manifest residual stands as recorded by Decision 2: OPEN / TRACKED / OWNED / VISIBLE — not an opening blocker; corrected or ratified as recorded drift during Batch P reconciliation; never silently accepted; never silently removed. CLI Mode B transport wiring is re-routed to the ECOS entry-debt register (addendum §8 row 4). Legacy governance-field census is absorbed into Batch P SHOULD scope. |

Notes:

- Ruling IDs follow the confirmed proposal in `conversation_history/governance/BATCH_P_OPENING_AUTHORITY_PACKAGE.md` §7 (interview item 7 adopted as proposed); the tech lead may renumber while the tranche is open (Batch-O session-log note precedent).
- Batch-O-scoped standing rules O-S1–O-S8 (`conversation_history/HITL-3/Batch-O/session-log.md` §2) expired with Batch O; where their disciplines correspond to Fugue Governance Core or skill rules, they remain in force through those instruments. No additional P-ID standing rules were minted at this opening; standing-rule re-adoption is a charter-evaluation matter.
- Adopted interview record (2026-10-12): items 1–7 and 9–11 adopted exactly as proposed; item 6 amended (design-documentation permission added); item 8 anchor title replaced; item 12 protected-area expectations replaced — verbatim capture in §5. Mode label, personnel, and record naming are interview-adopted defaults, amendable while the tranche is open.
- Session-log placement: this log lives inside its owning tranche's directory and cites other tranches' logs by path + locator only; no content is duplicated across tranche directories (anti-bleed rule).

---

## 3. Entry Preconditions Disposition

| # | Precondition | State at Phase 2 | Final disposition |
|---|---|---|---|
| T1 | Deterministic governed cluster path executes end-to-end | MET | MET — charter §9 T1 (`BATCH_O_CAPABILITY_ASSESSMENT.md` §5; O1/O7 records; ratification-accepted capability statement) |
| T2 | Provider transport on persona path | MET | MET — charter §9 T2 (Batch N N1/N6 records; assessment §6 item 1) |
| T3 | Coverage-before-activation corpus (252 cells, ledgered) | MET | MET — charter §9 T3 (o6 evidence L21–44, L252; assessment §2) |
| T4 | ChorusExecutor fence intact (act unperformed) | MET | MET as state — charter §9 T4 (assessment §4 C1; every O record `not_touched`) |
| G1 | Cluster execution/activation authority for the successor | PENDING-DECISION | RESOLVED BY AUTHORITY — A2 opening authorisation + A1 successor-bounded activation lift, expiring with Batch P closure (P-S1). Basis: O-R4 expired with Batch O (charter §8; `Batch-O/DECOR.md` L15; tranche-map L60–88) |
| G2 | Unfencing authority for the C1 act | PENDING-DECISION | RESOLVED BY AUTHORITY — A3.1: "Successor-bounded unfencing authority for the Batch P C1 act is confirmed, expiring with Batch P." (P-S1). O-R9 was Batch-O-bounded and expired; fence intact |
| G3 | Provider-path certified-surface authority | PENDING-DECISION | RESOLVED BY AUTHORITY — A3.2: "Provider-path certified-surface behaviour-change authority is granted for Batch P scope per charter §6 item 1, expiring with Batch P." (P-S2). D6-G posture |
| G4 | Charter approval | MET | MET — Decision 1: charter APPROVED WITH AMENDMENTS (`HITL-3_BATCH_P_PRE_OPENING_DECISIONS.md` §1); accepted as satisfied by Decision 4 |
| G5 | ADR-RX-01 lift (only if ADR work contemplated) | PAUSED | CARRIED FORWARD, NOT LIFTED — standing pause in force; ADR-RX-01 implementation is charter §7 WON'T scope; A3.5 confirms "ADR-RX-01 remains paused" (sources: `Batch-M/session-log.md` §39 L8564–8566; `Batch-O/DECOR.md` L127; `prior-tranche.md` §Standing Pauses item 1) |
| C1 | Consensus-before-arbitration ordering | MET | MET — O-R10 evidenced and satisfied (charter §9 C1; `Batch-O/DECOR.md` L27; §O.9); binding carried forward on CS5 if contemplated |
| C2 | Verbose/debug observability characterisation | UNKNOWN | RESOLVED BY DECISION (accepted risk) — A3.3: "Verbose/debug characterisation is accepted as an open item, absorbed into Batch P SHOULD scope via CS3 and resolved evidentially during execution." (charter §10 CS3; assessment §7 item 2) |
| C3 | xm8 manifest re-freeze decision | PENDING-DECISION | RESOLVED BY DECISION (confirmation) — A3.4: "The xm8 lockdown-manifest residual stands as recorded by Decision 2: OPEN, TRACKED, OWNED, VISIBLE; not an opening blocker; corrected or ratified as recorded drift during Batch P reconciliation." Manifest-owning authority identity remains UNKNOWN — never silently resolved (Decision 2; addendum §10 grant-2 model) |

Final disposition: 6 MET (T1–T4, G4, C1) · 3 resolved-by-authority (G1, G2, G3) · 1 accepted-risk (C2) · 1 confirmed-disposition (C3) · 1 carried-forward-paused (G5). No non-MET state was converted to MET; every non-MET item was resolved by an explicit, separately captured authority act (A1/A2/A3) or stands as a recorded carry-forward.

---

## 4. Initial Scope & Non-Goals

### Mandate

Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration (Decision 1 objective; charter §3–4) — advancing from materialised-and-demonstrated (deterministic, fenced, in-repo) to real LLM fan-out, retrievable per-run evidence, and installed-CLI reachability, under freshly recorded authority, preserving governance-carriage, ceilings-before-fan-out, identity/determinism, and coverage guarantees.

Interview item 6 addition (verbatim):

> Creation of supporting design documentation within docs/design is permitted where materially useful to the tranche objectives and subject to existing governance controls.

Scope (charter §6, as approved by Decision 1):

1. C1 unfencing act — ChorusExecutor fence removal under its own recorded authority confirmation (P-S1/A3.1) and evidence of the resulting surface change (CS1).
2. Provider-backed governed cluster path — real LLM fan-out on the governed route, carriage/ceilings preserved (CS2).
3. CLI persistence, trace retrieval, verbose/debug characterisation — per-run evidence retrievable; Q7 verbose/debug half resolved evidentially or explicitly bounded (CS3).
4. Packaging — include `cognition*` and evidence installed-script reachability (CS4).
5. Capability re-assessment — updated truth-scale assessment of Batch P's own outcomes (charter §6 item 5, §11.5).

Conditional in-scope items (enter only with their own recorded authority): consensus/response-contract placement; route-level dissent-sourcing mandate (CS5 — Still Open, not granted by this opening). Absorbed per A3.5: legacy governance-field census (Batch P SHOULD scope); CLI Mode B transport wiring re-routed out (ECOS entry-debt register).

Candidate work streams CS1–CS5 (charter §10) are non-binding recommendations pending charter evaluation at the first work session.

### Non-Goals

- ADR-RX-01 implementation — standing pause "no ADR-RX-01 implementation" remains in force; not lifted (Batch-M session-log §39 L8564–8566; Batch-O DECOR.md L127; A1/A3.5).
- Memory integration (memory_outputs, CR-17, DP-3) and retirement programmes (CR-12/CR-13/CR-06) — unchanged destinations.
- Runtime posture forks ×3 (runtime-carriage, runtime-normalisation, in-recovery) — post-closure tech-lead authority decisions; not reopened.
- Sutarti internals assessment — future-activation territory; existence-level ceiling stands.
- Roadmap amendment of the replaced Batch O definition ("Full-System Determinism & SHA Pinning") — separate-authority roadmap matter.
- Foundations promotion into docs/design/ (Batch-N foundations material, reconciliation routing row 13) — separate authority activity. This non-goal is unaffected by the item 6 permission: the permission covers new supporting design documentation motivated by Batch P work; it neither lifts nor amends the foundations-promotion non-goal.
- Promotion application of approved baseline-review findings — separate authority review of `PROMOTION_APPLICATION_PACKAGE.md`; never a tranche activity.
- Re-litigating Batch O outcomes — reconciliation, ratification, and capability findings are accepted and closed.

---

## 5. Opening Record

### Interview capture record (Phase 3, 2026-10-12)

- User statement: "Adopt items 1–7, 9–11 exactly as proposed."
- Item 6 addition (verbatim): "Creation of supporting design documentation within docs/design is permitted where materially useful to the tranche objectives and subject to existing governance controls."
- Item 8 replacement (verbatim): the proposed `DECOR-X.9.1 (Batch P Tranche Activation)` is replaced by `DECOR-X.9.1` with `Title: HITL-3 Batch P Governed Cluster Capability Completion`.
- Item 12 replacement (verbatim): "No protected-area work is presently mandated. Creation of supporting design documentation under docs/design is permitted when justified by tranche work and subject to existing approval controls. No ADR activity is authorised. ADR-RX-01 remains paused."
- Item 8 follow-up (anchor-ID origin): the `X.9.1` identifier does not originate in the Fugue agent files — the skills define only the generic `DECOR-<branch>.<seq>` convention; `DECOR-X.9.1` references in `.agents/skills/` are precedential citations (`FUGUE_SKILLS_VS_V24_GAP_ANALYSIS.md` L31–38, L56–57; `fugue-governance/work-model.md` §15). The identifier originates in Branch-0 tranche X.9 programme history (`archive/fugue_docs/session_logs/tranche-X.9/2026-05-29-branch-0-x9-session-log.md` §X.9.1 Implementation Ledger; `chorais/execution/x9_enforcement_contract.py` L1–5) and was first used as a DECOR anchor at Batch L activation (Batch-L session log §1 "Batch L Firsts"; Batch K ruling K-R4 (4a)). Full analysis: `.fugue/state/tranche-open-report.md`.

### Authority grants (verbatim)

Captured at the fugue-tranche-open Phase 3 interview, 2026-10-12, by explicit adoption of the proposed wordings in `conversation_history/governance/BATCH_P_OPENING_AUTHORITY_PACKAGE.md` §6. Authority: figurativelycthulhu (Tech Lead), per confirmed interview item 11.

**A1 — standing-pause lift** (lift sources: O-R4 expiry — `conversation_history/HITL-3/Batch-O/DECOR.md` L15; post-closure posture — `.fugue/state/prior-tranche.md` §Standing Pauses item 2; ADR-RX-01 pause source — `conversation_history/HITL-3/Batch-M/session-log.md` §39 L8564–8566 and `conversation_history/HITL-3/Batch-O/DECOR.md` L127):

```text
I lift the post-closure constraint on successor execution and grant a successor-bounded activation lift in favour of HITL-3 Batch P, expiring with Batch P closure. The ADR-RX-01 pause is explicitly not lifted and carries forward.
```

**A2 — opening authorisation** (under: Batch P Pre-Opening Authority Decisions, Decision 4 — READY FOR BATCH P OPENING FOLLOWING ENTRY BASELINE CAPTURE, `conversation_history/governance/HITL-3_BATCH_P_PRE_OPENING_DECISIONS.md` §1):

```text
I authorise opening HITL-3 Batch P. Formal Name: Governed Cluster Capability Completion.
```

**A3 — per-precondition decisions** (verbatim, one per item):

```text
A3.1 (G2): Successor-bounded unfencing authority for the Batch P C1 act is confirmed, expiring with Batch P.

A3.2 (G3): Provider-path certified-surface behaviour-change authority is granted for Batch P scope per charter §6 item 1, expiring with Batch P.

A3.3 (C2): Verbose/debug characterisation is accepted as an open item, absorbed into Batch P SHOULD scope via CS3 and resolved evidentially during execution.

A3.4 (C3): The xm8 lockdown-manifest residual stands as recorded by Decision 2: OPEN, TRACKED, OWNED, VISIBLE; not an opening blocker; corrected or ratified as recorded drift during Batch P reconciliation.

A3.5 (carry-forward confirmations): ADR-RX-01 remains paused; CLI Mode B transport wiring is re-routed to the ECOS entry-debt register (ROADMAP_ADDENDUM_HITL-3_LINEAGE.md §8 row 4); legacy governance-field census is absorbed into Batch P SHOULD scope (Batch-O/state/active-tranche.md L98–108).
```

### DECOR anchor reference

DECOR-X.9.1 — Title: HITL-3 Batch P Governed Cluster Capability Completion — activated 2026-10-12 by A2 opening authorisation. Promoted DECOR: `conversation_history/HITL-3/Batch-P/DECOR.md` (authoritative); staged working-state copy: `.fugue/state/tranche-decor.md`.

### Standing pauses carried forward

- "no ADR-RX-01 implementation" — CARRIED FORWARD; not lifted by A1 (A1 explicitly does not lift it; A3.5 confirms). (source: `Batch-M/session-log.md` §39 L8564–8566; `Batch-O/DECOR.md` L127; `prior-tranche.md` §Standing Pauses item 1)
- ChorusExecutor fence intact — the C1 unfencing act may be performed only under P-S1 authority (A3.1). (source: `prior-tranche.md` §Standing Pauses item 3; charter §6.1; assessment §4 C1)
- Consensus-before-arbitration ordering (O-R10) binds any arbitration work, including CS5 if contemplated. (source: `Batch-O/DECOR.md` L27; §O.9; charter §9 C1)

Lifted (not carried forward): the post-closure constraint on successor execution — lifted per A1, bounded to Batch P, expiring with Batch P closure (P-S1); the O-R9 unfencing posture — superseded for Batch P by A3.1 (P-S1).

### Protected-area expectations (interview item 12, verbatim)

> No protected-area work is presently mandated.
> Creation of supporting design documentation under docs/design is permitted when justified by tranche work and subject to existing approval controls.
> No ADR activity is authorised.
> ADR-RX-01 remains paused.

### Transition confidence

Score: 60 (MEDIUM)
Reason: Tier-1 successor charter consumed (+15); explicit predecessor closure + ratification evidence (+15 — closure-authority-record.md; ratification-record.md; tranche-map L76–88; prior-tranche.md); verbatim authority grants complete (+10 — A1, A2, A3.1–A3.5); consistent lineage (+10 — Decision 1 identity ↔ addendum Part 2 ↔ charter §2 resolution; charter §12 routing ↔ Batch-O SUCCESSOR_INPUTS; tranche map agree); startup state agrees with repository signals (+10 — tranche map current through Batch-O closure 2026-10-12; directory listings agree; startup-state retirement documented at `prior-tranche.md` L3). The "all preconditions MET" signal is not applied — three preconditions resolved by authority, one accepted-risk, one confirmed-disposition, one carried-forward-paused. No negative signals detected. Net: 60. MEDIUM (50–79): proceed; assumptions listed in `.fugue/state/tranche-open-report.md`. Decoupling rule: this score never extends P-S1/P-S2 beyond their Batch-P bound, never lifts "no ADR-RX-01 implementation", and never authorises work ahead of charter evaluation of CS1–CS5.

## 6. Work Session 1 — Charter Evaluation (2026-10-12)

**Directive (verbatim):** "Batch P — Work Session 1 — Execute Charter Evaluation — Evaluate: CS1 Unfencing; CS2 Provider-backed execution; CS3 Trace persistence; CS4 Reachability; CS5 Conditional governance items — against the approved mandate. Expected outcome: Workstream ordering, Work unit recommendations, Success criteria, Activation sequence."

**Executed:** Charter Evaluation Procedure v1.0 (`fugue-governance/procedures/charter-evaluation.md`) against the TIER-1 charter (`Batch-O/SUCCESSOR_TRANCHE_CHARTER.md`, approved with amendments by Decision 1) and the promoted DECOR/session-log. Record: `conversation_history/HITL-3/Batch-P/CHARTER_EVALUATION.md`.

**Outcome: READY WITH RECORDED RISKS.**

Key determinations:

- **Work streams:** CS1–CS4 APPROVED; CS5 APPROVED (conditional — per its own charter §10 authority condition; unscheduled); capability re-assessment tranche-wide (P5); census SHOULD (P6, per A3.5). None rejected.
- **Ordering:** P1 (C1 unfencing act, under P-S1) → P2 (provider-backed governed path, under P-S2) → P3 (CLI persistence/trace retrieval/observability) → P4 (packaging/installed reachability; may parallel P3) → P5 (capability re-assessment); P6 SHOULD after P5; P7/CS5 unscheduled pending its own recorded authority decisions (O-R10 binds if contemplated).
- **Closure criteria PC1–PC7 set** (PC1–PC5 verbatim-confirmed from charter §11; PC6–PC7 amended-derived from DECOR exit expectations); none TBD; amendable while open.
- **Deferred items:** 20 rows dispositioned (ADOPT / DEFER / REJECT / OUT OF SCOPE); two items surfaced by the review that charter §12's table omitted — the skeleton-docstring alignment grant (still live on disk; first-contact tech-lead grant required for `cognition/governance/arbiter.py` / `cognition/cluster/model.py`) and the exact-shape metadata residual (adopted as Batch P regression-test practice).
- **V-3 accounting** (charter §13 requirement): the procedure's Success Definition truncation verified on disk (file terminates mid-sentence at L372–373); the evaluation completes on the procedure's substantive requirements; the defect stays RECORDED and OPEN for normal governance maintenance; not fixed under this tranche.
- **Standing-rule re-adoption** (reserved at DECOR L19): recommendation recorded — core-backed disciplines remain in force through the core/skills; Batch-P-specific disciplines (residual-aware full-suite discipline, real-wired tests, no unsolicited commits, no speculative implementation, impasse-pause) proposed as P-S4–P-S8 pending tech-lead confirmation at commencement.

---

## 7. Work Session 2 — Commencement Authority, Docstring First-Contact Grant, and P1 Execution (2026-10-12)

### 7.1 Tech-lead rulings received (captured verbatim)

Two rulings were received from the tech lead (figurativelycthulhu) following the Work Session 1 charter evaluation. They are captured verbatim below; no wording is paraphrased, reordered, or summarised. Ruling IDs are assigned executor-side per the DECOR.md L18 renumberability note (the tech lead may renumber while the tranche is open); no standing-rule IDs are minted by these rulings.

**P-R1 — Batch P Commencement Authority** (verbatim):

```text
Batch P Commencement Authority

Authority:
figurativelycthulhu

Decision:

The outcome of Batch P Charter
Evaluation is accepted.

Disposition:

READY WITH RECORDED RISKS

Commencement of P1 is authorised.

P1 is designated the first active
work unit of Batch P.

P1 Scope:

C1 unfencing act and surface-change
evidence.

Execution of P1 shall operate under:

- P-S1
- Batch P charter
- DECOR-X.9.1
- standing constraints and exclusions

No authority is granted beyond P1 by
this ruling.

Subsequent work-unit commencement
remains subject to normal governance
control.

Signed:

figurativelycthulhu
Tech Lead
```

**P-R2 — Docstring First-Contact Grant** (verbatim):

```text
Docstring First-Contact Grant

Authority:
figurativelycthulhu

Decision:

Batch P may inspect, analyse,
document, and reconcile

- cognition/governance/arbiter.py
- cognition/cluster/model.py

upon first contact.

This grant does not authorise
behavioural modification.

This grant does not authorise
implementation.

Any behavioural change remains
subject to separate authority.

Purpose:

Resolve documentation / implementation
reality alignment and prevent first-
contact governance deadlock.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping (against `CHARTER_EVALUATION.md` §12 standing items; resolution addendum recorded there as §13 — Batch-O §12 Resolution Addendum precedent):

| Standing item | Disposition |
|---|---|
| 1 — Outcome acceptance + commencement of P1 | **RESOLVED by P-R1** — evaluation outcome accepted (READY WITH RECORDED RISKS); P1 commencement authorised; P1 designated first active work unit; scope fixed to "C1 unfencing act and surface-change evidence"; execution under P-S1, the Batch P charter, DECOR-X.9.1, and standing constraints and exclusions; no authority granted beyond P1; subsequent work-unit commencement remains subject to normal governance control. |
| 3 — Skeleton-docstring alignment grant | **RESOLVED by P-R2** — inspection, analysis, documentation, and reconciliation granted on first contact with `cognition/governance/arbiter.py` and `cognition/cluster/model.py`; behavioural modification and implementation explicitly NOT authorised; any behavioural change requires separate authority. The grant enables documentation-class work only; it does not open either file's behaviour (deferred-item row 19 posture). |
| 2 — CS5 activation decisions | **Unchanged — still open.** Neither ruling addresses the two constituent decisions (consensus/response-contract placement; route-level dissent-sourcing mandate); CS5 remains unscheduled and blocked; O-R10 binds if contemplated. |
| 4 — Standing-rule re-adoption (P-S4–P-S8 recommendation) | **Unchanged — still open.** Neither ruling confirms nor omits the recommendation; no P-S4–P-S8 IDs are minted (no standing rules are created by these rulings). P1 proceeds under P-R1's explicit grant, whose governing set (P-S1; Batch P charter; DECOR-X.9.1; standing constraints and exclusions) does not require the re-adoption; the recommendation remains pending tech-lead disposition. |

Posture notes:

- P-R1's governing set is the execution frame for the P1 act recorded in §7.2; the act's record cites its own P-S1 authority confirmation at execution (DECOR.md L72 posture; PC1).
- P-R2 modifies no standing pause: "no ADR-RX-01 implementation" remains in force; protected-area rules (interview item 12) are unaffected — documentation of the two named files is in-place docstring content in `cognition/`, not a `docs/` write.
- P-R2's "reconcile" grant does not authorise arbitration; O-R10 consensus-before-arbitration remains binding on any arbitration work.
- Registry propagation: P-R1/P-R2 rows added to `DECOR.md` (post-activation addendum; Batch-O O-R9–O-R11 precedent); resolution addendum recorded at `CHARTER_EVALUATION.md` §13.

### 7.2 P1 execution record — C1 unfencing act & surface-change evidence (2026-10-12)

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture and PC1):

- **P-R1** — commencement of P1 authorised; P1 scope "C1 unfencing act and surface-change evidence"; governing set P-S1; Batch P charter; DECOR-X.9.1; standing constraints and exclusions (verbatim §7.1; DECOR.md P-R1 row).
- **P-S1** — A1 successor-bounded activation lift + A3.1 unfencing confirmation: "Successor-bounded unfencing authority for the Batch P C1 act is confirmed, expiring with Batch P." (session-log §5; DECOR.md L12).
- Charter §6.1 (C1 unfencing act); `CHARTER_EVALUATION.md` §8 P1 row (work unit + exit evidence); §9 PC1.

**Surface change (before/after)** — `chorais/runtime/chorus_executor.py`:

- **BEFORE** (entry posture T4; every Batch O record `not_touched`): fenced placeholder — the class carried `_error = UnsupportedRuntimeSurfaceError(surface="ChorusExecutor", operation="execute", code="runtime.surface.unsupported", ...)` and `execute()` raised it unconditionally. Pinned by `tests/unit/test_runtime_surface_fencing_xm4.py::test_chorus_executor_execute_is_structurally_fenced` and `tests/mvp/test_xm7_full_system_validation.py::test_fenced_runtime_surfaces_raise_structured_errors` (chorus branch). The pre-act state remains recoverable from the tracked file's working-tree diff.
- **AFTER**: the fence (error attribute + unconditional raise path) is removed; `execute(*, query, actor_reference, execution_id, trace_id=None, runtime_hub=None, repo_root=None)` performs one delegated cluster execution through the ONE shared delegation bridge (R8 — `run_cognition_delegation`): D-8 identity computation (stage `cognition.cli`, fresh-execution counter 1) → NATOS request materialisation (D-2) → `CognitionEngineRuntime.execute_delegation` (the materialised Batch O O1 cluster route: member resolution through the single resolver path, the authoritative orchestrator pipeline — fan-out, epistemic scoring, cluster weights, consensus aggregation, cluster execution, governance evaluation — O-R10: consensus precedes arbitration, adjudication inert) → loud response dematerialisation. Returns `(response, response_envelope)`. The code docstring carries the authority citation.

**Work-unit artefacts:**

- Code: `chorais/runtime/chorus_executor.py` (unfenced surface).
- Test amendments: chorus branches removed from `tests/unit/test_runtime_surface_fencing_xm4.py` and `tests/mvp/test_xm7_full_system_validation.py` — their OTHER fences (factory async/distributed; distributed-scena discovery) remain intact and pinned, with provenance comments naming this act.
- New work-unit test: `tests/test_hitl_3_batch_p_p1_unfencing_act.py` — 7 tests: the surface executes the governed cluster route (real fan-out, output shape, default-profile governance, empty adjudication, string trace reference); D-8 identity echo verbatim (exact-shape `replay_metadata`, identity-derived envelope id); payload determinism (payload, trace_hash, envelope id); fence attribute/raise path gone and no `provider` parameter on the surface; retained factory fences; retained discovery fence; route-level provider-refusal regression guard (M.5.3 unchanged).
- Fixture: `tests/fixtures/hitl_3/batch_p/p1-cluster-manifest.json` (`p1_unfence_cluster`, declared membership `analyst@1.0.0`/`strategist@1.0.0`; mirrors the O1 fixture structure — members resolve through the proven stdlib resolver path).
- Evidence: `tests/results/HITL-3/Batch-P/p1-unfencing-act-pytest.txt` (P1 suite + amended pinners: 25 passed, 12 subtests passed); `tests/results/HITL-3/Batch-P/p1-cluster-regression-pytest.txt` (Batch O O1–O7, Batch M chorus validation contract, M5S2 request assembly: 170 passed); `tests/results/HITL-3/Batch-P/p1-xm8-residual-posture-pytest.txt` (residual posture observation, below).

**not_touched:**

- `cognition/` — no engine, runtime, governance, cluster, delegation, or trace module modified; the surface routes to the materialised route as-is. The P-R2 docstring files (`cognition/governance/arbiter.py`, `cognition/cluster/model.py`) were not touched — no first contact arose in P1.
- Provider path / M.5.2 assembly — no transport wiring on the surface or the route (P-S2/P2 territory); the provider refusal at `cognition/engine/runtime.py` L243–248 is unchanged and pinned.
- CLI bridge and carriage — `run_cognition_delegation`, `PersonaExecutor`, ingress, and governance carriage (envelope-borne > authored > default) unchanged.
- Retained fences — `ExecutionEngineFactory` async/distributed mode fences, `RuntimeRegistryHubBuilder` discovery fence, and the `surface_fence` module itself (`UnsupportedRuntimeSurfaceError` remains in service for those fences).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (approval-gated; no ADR activity authorised per interview item 12; the standing pause "no ADR-RX-01 implementation" remains in force).
- xm8 lockdown manifest — untouched (P-S3 posture: OPEN/TRACKED/OWNED/VISIBLE; owning-authority identity UNKNOWN, never silently resolved).
- No git commits (no unsolicited commits).

**Residual interaction (recorded, not reconciled):** the xm8 lockdown manifest pins `chorais/runtime/chorus_executor.py` (frozen hash of the fenced placeholder). The C1 act necessarily changes that file's hash; post-act observation (`p1-xm8-residual-posture-pytest.txt`) shows `chorais/runtime/chorus_executor.py` among the manifest-mismatch subfailures, alongside the pre-existing entry-baseline R1 mismatches (`chorais/governance_metadata_family.py`, `chorais/runtime/persona_executor.py`, chord generated parser files). The residual is never silently accepted, corrected, or removed here: manifest correction/re-freeze is the external manifest-owning authority's act, dispositioned as recorded drift at Batch P reconciliation (Decision 2; addendum §10 grant-2 model).

**P1 status:** execution complete — the C1 unfencing act performed under P-S1/A3.1 with surface-change evidence; PC1's authority-confirmation requirement is evidenced by this record and the code-level citation; the deterministic governed path is regression green. Acceptance of the P1 record remains a tech-lead decision per normal governance control (P-R1: "Subsequent work-unit commencement remains subject to normal governance control"; Batch-O O-R12 precedent). P2 (provider-backed governed cluster path, under P-S2) is next in the approved ordering and awaits separate commencement authority. — **Accepted 2026-10-12 by P-R3 (§8.1).**

---

## 8. Work Session 2 (continued) — P1 Acceptance, xm8 Posture, P2 Commencement, and P2 Execution (2026-10-12)

### 8.1 Tech-lead ruling received (captured verbatim)

A third ruling was received from the tech lead (figurativelycthulhu). Captured verbatim; no wording is paraphrased, reordered, or summarised. Ruling ID assigned executor-side per the DECOR.md L18 renumberability note; no standing-rule IDs are minted.

**P-R3 — Batch P Work Session 2 Authority** (verbatim):

```text
Batch P Work Session 2 Authority

Authority:
figurativelycthulhu

Decision:

The P1 execution record is accepted.

The recorded evidence demonstrates:

- completion of the C1 unfencing act
- recorded surface change
- successful regression outcome
- compliance with Batch P authority
  boundaries

The xm8 interaction is accepted as a
surfaced residual under the existing
OPEN / TRACKED / OWNED / VISIBLE
posture.

No additional disposition is created.

P2 commencement is authorised.

P2 Scope:

Provider-backed governed cluster path.

Execution remains bounded by:

- P-S2
- Batch P charter
- DECOR-X.9.1
- Batch P standing constraints

No authority is granted beyond P2 by
this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P1 execution record acceptance | **RESOLVED by P-R3** — the §7.2 status note's reserved tech-lead decision is exercised: the record is accepted, with its four evidenced demonstrations (C1 unfencing act completion; recorded surface change; successful regression outcome; compliance with Batch P authority boundaries). PC1's evidence package (authority-confirmation record; surface-change evidence; deterministic governed path regression green) is accepted as recorded; formal PC1 disposition remains a reconciliation act. |
| xm8 interaction | **Accepted as a surfaced residual** — the §7.2 residual interaction record is accepted under the existing P-S3 posture (OPEN / TRACKED / OWNED / VISIBLE); "No additional disposition is created": the residual is neither corrected nor ratified by this ruling; its correction-or-ratification-as-recorded-drift destination (Batch P reconciliation, Decision 2; addendum §10 grant-2 model) stands unchanged; the manifest-owning authority identity remains UNKNOWN. |
| P2 commencement | **AUTHORISED** — activation-sequence step 2 (`CHARTER_EVALUATION.md` §8) is active. P2 scope named explicitly by the ruling: "Provider-backed governed cluster path." Execution bounded by P-S2, the Batch P charter, DECOR-X.9.1, and Batch P standing constraints; "No authority is granted beyond P2 by this ruling." |
| Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) | **Unchanged — still open.** Neither is addressed by P-R3; no P-S4–P-S8 IDs are minted. |

Posture notes:

- P-R3's governing set for P2 (P-S2; Batch P charter; DECOR-X.9.1; Batch P standing constraints) is the execution frame for the P2 act to be recorded in §8.2; the act's record will cite its own P-S2/A3.2 authority confirmation at execution.
- P-R3 modifies no standing pause: "no ADR-RX-01 implementation" remains in force; protected-area rules (interview item 12) are unaffected; O-R10 consensus-before-arbitration remains binding.
- Registry propagation: P-R3 row added to `DECOR.md`; disposition recorded at `CHARTER_EVALUATION.md` §14.

**Next step (authority-gated):** P2 execution under P-R3's governing set (P-S2; Batch P charter; DECOR-X.9.1; Batch P standing constraints); the design rulings received during P2 and the P2 execution record are captured in §8.2. No authority beyond P2 is granted by P-R3.

---

### 8.2 P2 execution record — provider-backed governed cluster path (2026-10-12)

**P-R4 — Batch P P2 design rulings received (captured verbatim)**

Two design rulings were received from the tech lead (figurativelycthulhu) during P2 design, delivered together and recorded here as P-R4 (design decisions D1 and D2). Captured verbatim; no wording is paraphrased, reordered, or summarised. Ruling ID assigned executor-side per the DECOR.md L18 renumberability note; no standing-rule IDs are minted.

**D1** (verbatim):

```text
D1:
Confirmed.

P-S2 covers orchestrator.py where
required to implement provider-backed
governed cluster execution.

Implementation shall extend the
existing authoritative pipeline and
shall not create an alternative
execution pipeline.

Governance, admissibility, consensus,
cluster coordination, and trace flow
remain authoritative and centralised.
```

**D2** (verbatim):

```text
D2:

Option 1 approved.

ChorusExecutor.execute may carry an
optional provider transport following
the existing transport-carrying
precedent.

Provider transport remains optional.

Absence of transport preserves the
deterministic path.

Presence of transport enables the
provider-backed governed route within
the existing authoritative pipeline.

No CLI Mode B work is authorised.
No ECOS-routed work is absorbed.
```

Disposition mapping:

| Element | Disposition |
|---|---|
| D1 (orchestrator coverage; single pipeline) | **APPLIED** — the provider fan-out is implemented in-bound to the orchestrator: `CognitionOrchestrator.execute` gains an optional injectable fan-out stage (`persona_execution`; default `None` → `_execute_personas`, the deterministic path byte-identical), and the provider fan-out is the new orchestrator method `execute_personas_via_provider`, reached from the delegation route via `self.execute(..., persona_execution=...)`. One authoritative pipeline extended; no alternative execution pipeline created; governance, admissibility (ceilings-before-fan-out), consensus, cluster coordination, and trace flow remain the authoritative centralised stages (pinned by the P2 tests and the unchanged deterministic pins). |
| D2 (host transport entry; optionality) | **APPLIED** — `ChorusExecutor.execute` carries `provider: str = ""` and `provider_transport: Any = None` following the existing transport-carrying precedent (`PersonaExecutor._invoke_cognition_delegation`). Provider transport remains optional: absence preserves the deterministic path (pinned byte-identical); presence enables the provider-backed governed route within the existing authoritative pipeline. No CLI Mode B work is performed (CLI command handlers construct no transports); no ECOS-routed work is absorbed. |

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture and PC2):

- **P-R3** — commencement of P2 authorised; P2 scope "Provider-backed governed cluster path"; governing set P-S2; Batch P charter; DECOR-X.9.1; Batch P standing constraints; "No authority is granted beyond P2 by this ruling." (verbatim §8.1; DECOR.md P-R3 row).
- **P-R4** — design rulings D1/D2 (verbatim above; DECOR.md P-R4 row): D1 extends P-S2 coverage to `orchestrator.py` where required and binds the implementation to the existing authoritative pipeline; D2 authorises the optional host transport entry on `ChorusExecutor.execute`.
- **P-S2** — provider-path certified-surface behaviour-change authority for Batch P scope, expiring with Batch P (A3.2; DECOR.md P-S2 row). Posture note: P-S2's recorded text cites "charter §6 item 1" while the DECOR routed-items locator names "charter §6.2/§10 CS2" — the inherited item-numbering tension is NOT silently resolved; P-R3's scope naming ("Provider-backed governed cluster path") governs the act; code-level citations use "charter §6.2" consistent with DECOR row 2.
- Charter §6.2 (provider-backed governed cluster path — real LLM fan-out on the governed route, carriage/ceilings preserved, CS2; DECOR.md routed-items row 2 locator); `CHARTER_EVALUATION.md` §8 row P2 (work unit + exit evidence); §9 PC2.

**Surface change (before/after):**

1. `cognition/engine/orchestrator.py`:
   - **BEFORE**: the persona fan-out ran only through the private deterministic `_execute_personas`; no injectable fan-out seam; no provider fan-out method; the module carried no P2 content.
   - **AFTER**: `execute(..., *, persona_execution: Callable[[Sequence[PersonaModel], ExecutionContext], Sequence[PersonaExecutionResult]] | None = None)` — when provided, ONLY the persona fan-out stage is overridden; default `None` keeps the deterministic path byte-identical (pinned). New public `execute_personas_via_provider(persona_models, context, provider_invocation)` — mirrors `_execute_personas` stage-for-stage (the shared deterministic pre-execution prompt stage `prepare_persona_prompt` is reused verbatim; every post-execution stage — after hooks, `persona_executed` trace event, result construction, post-execution behaviour evaluation, IO validation — is identical); the host-supplied `provider_invocation(persona, stage)` returns the member's provider-mediated output extension (output text plus provider block), merged onto the deterministic payload base, with the provider block echoed into result metadata. Admissibility is NOT re-checked in the fan-out — the fan-out ceiling is enforced in `execute` BEFORE the stage (ceilings-before-fan-out, O5). The code docstring carries the authority citation.
2. `cognition/engine/runtime.py`:
   - **BEFORE**: the cluster branch refused any provider transport unconditionally (the O1-pinned blanket refusal); provider request-artefact assembly existed only for the M.5.2 seam and the M.5.3 persona delegated path (single whole-delegation preparation).
   - **AFTER**: the cluster branch routes on transport presence — transport present → `_execute_cluster_delegation_provider` (routing check → member resolution through the single resolver path → context + O5 carriage → `self.execute(..., persona_execution=...)` → deterministic-identical response mapping); transport absent → deterministic cluster route unchanged (the blanket refusal is removed). New `_require_provider_routing` static helper — the single source of the M-S9 refusal message ("delegated request carries no provider routing; provider-ready request assembly requires runtime_metadata['provider']"), shared by the M.5.2 assembly path and the P2 cluster route (DP-7: routing remains host-owned execution metadata — cognition neither selects nor defaults providers). `_assemble_provider_request_artefact` gains `stage: Any = None` — per-member single preparation, so each member is prepared exactly once (one assembly implementation, no parallel artefact construction). Refusal-semantics change recorded: the O1-era blanket refusal is superseded — refusal now arises only from the routing check (M-S9, single-sourced) at both routes; the O1 pin is amended accordingly (its loud-refusal-before-execution subject is preserved).
3. `chorais/cli/cognition_integration.py`:
   - **BEFORE**: `run_cognition_delegation` carried no transport across the bridge; the `provider` routing field (`requested_provider` / `runtime_metadata['provider']`, DP-7; D-8 identity input) was already carried with default `""`.
   - **AFTER**: gains `provider_transport: Any = None`, forwarded to `CognitionEngineRuntime().execute_delegation(...)`; the docstring records the P2 carriage authority. Absence of transport preserves the deterministic path; CLI command handlers construct no transports (D2: no CLI Mode B work).
4. `chorais/runtime/chorus_executor.py`:
   - **BEFORE** (post-P1): `execute(*, query, actor_reference, execution_id, trace_id=None, runtime_hub=None, repo_root=None)` — deterministic governed cluster execution only; docstrings carried the P1 authority citation.
   - **AFTER**: `execute(..., provider: str = "", provider_transport: Any = None)` — both forwarded across the ONE shared delegation bridge; the module docstring gains the P2 paragraph and the class docstring the P2 authority citation (P-R4 D2; P-R3/P-S2/A3.2; DECOR-X.9.1; charter §6.2). Absence of transport (the defaults) preserves the deterministic path exactly. The pre-P2 state remains recoverable from the tracked files' working-tree diff.

**Implementation notes (recorded):**

- Provider member payload = deterministic base extended (IO-contract reconciliation): the first payload shape attempted ({"persona_id", "output", "provider"} only) failed `validate_persona_output` because stdlib personas declare `required_output_fields: ["persona_id", "prompt", "input_payload"]` — the persona IO contract is uniform across execution modes. Final shape: the deterministic base payload {"persona_id", "prompt", "input_payload"} extended with the provider invocation's dict ({"output", "provider"}) — provider-executed members satisfy exactly the same output contract as deterministic members; the provider block is echoed into result metadata for downstream auditability; member identity rides `signal.metadata.persona_id` via artefact reuse — no artefact contract expansion.
- Public method naming: the provider fan-out is a new PUBLIC orchestrator method (`execute_personas_via_provider`), named for its role; `_execute_personas` remains the deterministic default and its body is unchanged.
- Single-source refusal: `_require_provider_routing` single-sources the M-S9 message shared by the existing M.5.2 assembly path and the new P2 cluster route — one refusal wording, no parallel strings.

**Work-unit artefacts:**

- Code: `cognition/engine/orchestrator.py`; `cognition/engine/runtime.py`; `chorais/cli/cognition_integration.py`; `chorais/runtime/chorus_executor.py`.
- Fixture: `tests/fixtures/hitl_3/batch_p/p2-provider-cluster-manifest.json` (`p2_provider_cluster`, declared membership `analyst@1.0.0`/`strategist@1.0.0`; mirrors the P1/O1 fixture structure — members resolve through the proven stdlib resolver path).
- New work-unit test: `tests/test_hitl_3_batch_p_p2_provider_cluster_path.py` — 10 tests: the provider-backed governed cluster route executes end-to-end through the ONE authoritative pipeline (declare → route → fan-out → coordinate → forward; golden `PROVIDER_EXECUTED:` member outputs); per-member provider artefacts auditable and member-distinct; the fan-out ceiling is enforced BEFORE fan-out on the provider route; governance carriage preserved (envelope-borne > authored > default); payload determinism (deterministic base extended with the provider dict); cluster route refused without provider routing (M-S9); persona route refused without provider routing (M-S9 — M.5.2/M.5.3 semantics unchanged, single-sourced message); M.5.3 persona provider path unchanged; deterministic cluster route unchanged without transport; live crossing (below).
- Pin amendments (subjects preserved, P2 surface recorded): O1 `test_cluster_route_with_provider_transport_refused` — the blanket cluster refusal is superseded; the pin now exercises a transport present with provider routing absent and expects the single-sourced M-S9 refusal before any execution; P1 `test_surface_carries_no_fence_attribute_or_raise_path` — the P1-era "no `provider` parameter" assertion is superseded by P-R4 D2: the pin now asserts `provider`/`provider_transport` present with defaults; the P1 ChorusExecutor class-docstring pin now covers the P2 paragraph; P1 `test_route_still_refuses_provider_backed_cluster_execution` — expects the M-S9 message (route-level loud-refusal regression guard preserved).
- Evidence artefacts: `tests/results/HITL-3/Batch-P/p2-provider-cluster-path-pytest.txt` (P2 suite: 9 passed, 1 skipped — the skip is the live gate, below); `p2-pin-suites-pytest.txt` (O1 + P1 suites: 29 passed); `p2-cluster-regression-pytest.txt` (O1 + P1 + P2 + M5S3 + N1 production transport: 78 passed, 2 skipped — both live-gated, skipped stays skipped); `p2-xm8-residual-posture-pytest.txt` (residual posture observation, below); `p2-live-provider-crossing.txt` (live crossing: 1 passed in 15.08s, below).

**Live crossing evidence (PC2 target):** `TestP2LiveProviderCrossing::test_live_provider_backed_cluster_crossing_real_ollama` — PASSED 2026-10-12 (1 passed in 15.08s; executed separately from the suite run after the endpoint became reachable): one real provider-backed, governance-carried cluster crossing against the remote Ollama endpoint `http://192.168.68.86:11434` (model `gemma4:12b`; AC-1 posture — remote, never localhost; N1/Batch-M §21.7 precedent): two real member generations through the same authoritative pipeline (declare → route → fan-out → coordinate → forward); the host-owned live transport uses the ratified N1/M.5.3 wire pattern (`stream: False`, `think: False`, bounded `num_predict: 256`; prompt = the engine artefact's rendered `signal.text`); the response's selected-output provider block evidences `provider_name: "ollama"` / `model_name: "gemma4:12b"`; the crossing is governed and traced like any cluster execution. This evidences §9 PC2's closure target (at least one provider-backed, governance-carried cluster execution demonstrated end-to-end with evidence artefacts, carriage/ceilings preserved, loud refusal semantics retained where provider routing is absent); formal PC2 disposition remains a reconciliation act. Risk PR4 discipline held: the suite-run skip was recorded as a skip; nothing was recorded as passed without execution.

**not_touched:**

- Deterministic route internals — `_execute_personas` body unchanged; deterministic cluster route unchanged without transport (pinned); M.5.3 persona provider path unchanged (pinned).
- `cognition/governance/arbiter.py`, `cognition/cluster/model.py` — the P-R2 docstring files were not touched; no first contact arose in P2.
- Governance, admissibility, consensus, cluster-coordination, and trace modules — unchanged (D1: the provider route reuses the authoritative centralised stages; no governance logic moved or forked).
- CLI Mode B — no CLI Mode B work performed (D2); no ECOS-routed work absorbed (D2); CLI Mode B transport wiring remains routed to the ECOS entry-debt register (addendum §8 row 4).
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (no ADR activity authorised per interview item 12; the standing pause "no ADR-RX-01 implementation" remains in force).
- xm8 lockdown manifest — untouched (P-S3 posture: OPEN/TRACKED/OWNED/VISIBLE; owning-authority identity UNKNOWN, never silently resolved).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).

**Residuals:**

- xm8 interaction (recorded, not reconciled): the P2 act again changed the hash of the pinned `chorais/runtime/chorus_executor.py` (mismatched since the P1 act; the manifest still freezes the fenced-placeholder-era hash). Post-P2 observation (`p2-xm8-residual-posture-pytest.txt`): the manifest-mismatch subfailure set is UNCHANGED in membership from the P1 observation — `chorais/governance_metadata_family.py`, `chorais/runtime/chorus_executor.py`, `chorais/runtime/persona_executor.py`, and the three chord generated parser files (the pre-existing entry-baseline R1 set). `cognition/engine/orchestrator.py` and `cognition/engine/runtime.py` are not XM8-pinned (the manifest's own m5s3_re_pinned note records: "Cognition engine (cognition/engine/runtime.py) is not XM8-pinned."). The residual remains under the P-S3 posture — never silently accepted, corrected, or removed; correction or ratification-as-recorded-drift is the external manifest-owning authority's act at Batch P reconciliation (Decision 2; addendum §10 grant-2 model; owner identity UNKNOWN).
- Full-suite residuals R1–R3 — unchanged (xm8 as above; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure; destinations per Decision 2 / the Batch P reconciliation inventory).

**P2 status:** execution complete — the provider-backed governed cluster path implemented under P-R3/P-R4 (D1/D2) with the act's own P-S2/A3.2 authority confirmation recorded here; the deterministic path is pinned byte-identical without transport; loud refusal semantics are single-sourced (M-S9); the regression slice is green (78 passed, 2 live-gated skips); the live crossing passed against the real backend. Acceptance of the P2 record remains a tech-lead decision per normal governance control (P-R3: "No authority is granted beyond P2 by this ruling"; Batch-O O-R12 precedent). P3 (CLI persistence, trace retrieval, verbose/debug characterisation) is next in the approved ordering and awaits separate commencement authority — this session does not self-commence P3.

Registry propagation: P-R4 row added to `DECOR.md`; disposition recorded at `CHARTER_EVALUATION.md` §15; the session-log status line is updated (P2 executed; live crossing passed).

---

## 9. Work Session 2 (continued) — P2 Acceptance, xm8 Scheduling, and P3 Commencement (2026-10-12)

### 9.1 Tech-lead ruling received (captured verbatim)

A fifth ruling was received from the tech lead (figurativelycthulhu). Captured verbatim; no wording is paraphrased, reordered, or summarised. Ruling ID assigned executor-side per the DECOR.md L18 renumberability note; no standing-rule IDs are minted.

**P-R5 — Batch P Work Session 2 Authority** (verbatim):

```text
Batch P Work Session 2 Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The P2 execution record is accepted.

The recorded evidence demonstrates:

- provider-backed governed cluster execution
  within the authoritative pipeline

- governance-carried execution

- preservation of admissibility,
  ceilings-before-fan-out,
  cluster coordination,
  consensus,
  and trace flow

- successful live-provider execution
  against the recorded provider target

- compliance with P-R4,
  P-S2,
  the Batch P charter,
  and DECOR-X.9.1 authority boundaries

Disposition:

P2 COMPLETE

The xm8 residual remains under the
recorded posture:

OPEN
TRACKED
OWNED
VISIBLE

Its continued appearance during P1 and P2
is expected and correctly surfaced.

No additional xm8 disposition is created
by this ruling.

xm8 Scheduling Decision

The xm8 lockdown manifest is not to be
re-frozen during P3 or P4.

The manifest review, correction, and
re-freeze activity is scheduled as a
late-stage Batch P provenance activity
immediately prior to reconciliation.

Purpose:

- capture the final accepted HITL-3
  capability state

- avoid repeated manifest churn during
  active implementation

- support closure provenance and
  deterministic hash evidence

Expected sequence:

P3
CLI persistence, trace retrieval,
verbose/debug characterisation

↓

P4
Packaging and installed reachability

↓

P5
Capability assessment

↓

xm8 Manifest Review
and Provenance Freeze

↓

Reconciliation

↓

Ratification

↓

Closure

During execution the xm8 residual shall:

- remain surfaced
- remain highlighted
- remain attributable to the manifest-
  owning authority
- remain visible in validation outputs

It must not be silently corrected,
silently ignored,
or silently removed.

P3 Commencement Authority

P3 is authorised to commence.

Scope:

CLI persistence,
trace retrieval,
verbose/debug characterisation.

Execution remains bounded by:

- Batch P charter
- DECOR-X.9.1
- existing authority grants
- standing constraints
- residual discipline

No authority is granted beyond P3
by this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P2 execution record acceptance | **RESOLVED by P-R5 — disposition P2 COMPLETE.** The §8.2 status note's reserved tech-lead decision is exercised: the record is accepted, with its five evidenced demonstrations (provider-backed governed cluster execution within the authoritative pipeline; governance-carried execution; preservation of admissibility, ceilings-before-fan-out, cluster coordination, consensus, and trace flow; successful live-provider execution against the recorded provider target; compliance with P-R4, P-S2, the Batch P charter, and DECOR-X.9.1 authority boundaries). PC2's evidence package is accepted as recorded; formal PC2 disposition remains a reconciliation act. |
| xm8 residual | **Posture unchanged** — remains under the recorded P-S3 posture (OPEN / TRACKED / OWNED / VISIBLE); its continued appearance during P1 and P2 "is expected and correctly surfaced"; "No additional xm8 disposition is created by this ruling." |
| xm8 Scheduling Decision | **RECORDED** — the xm8 lockdown manifest is not to be re-frozen during P3 or P4; manifest review, correction, and re-freeze are scheduled as a late-stage Batch P provenance activity immediately prior to reconciliation (purpose: capture the final accepted HITL-3 capability state; avoid repeated manifest churn during active implementation; support closure provenance and deterministic hash evidence). During execution the residual shall remain surfaced, highlighted, attributable to the manifest-owning authority, and visible in validation outputs — never silently corrected, silently ignored, or silently removed. This orders the DECOR exit expectation's correction-or-ratification act (PC6; routed-items row): the freeze is a late-stage provenance activity immediately prior to reconciliation, not a P3/P4 execution activity. |
| Expected sequence | **RECORDED as expected ordering, not blanket authorisation** — P3 → P4 → P5 → xm8 Manifest Review and Provenance Freeze → Reconciliation → Ratification → Closure. The ruling grants no authority beyond P3: P4/P5 commencement and the manifest-freeze activity itself remain subject to normal governance control (separate recorded rulings). |
| P3 commencement | **AUTHORISED** — activation-sequence step 3 (`CHARTER_EVALUATION.md` §8; authority gate "None new", A3.3 bounding verbose/debug) is active. P3 scope named explicitly by the ruling: "CLI persistence, trace retrieval, verbose/debug characterisation." Execution bounded by the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; "No authority is granted beyond P3 by this ruling." |

Posture notes:

- P-R5's governing set for P3 (Batch P charter; DECOR-X.9.1; existing authority grants; standing constraints; residual discipline) is the execution frame for the P3 act to be recorded in §9.2; the act's record will cite its own authority confirmation at execution (DECOR.md L72 posture; §9 PC3).
- The xm8 scheduling decision changes the TIMING of the manifest review/correction/re-freeze — not the residual's discipline: during P3/P4 execution the residual remains surfaced, highlighted, attributable, and visible in validation outputs, never silently corrected, ignored, or removed (P-S3 posture; Decision 2; addendum §10 grant-2 model).
- P-R5 modifies no standing pause: "no ADR-RX-01 implementation" remains in force; protected-area rules (interview item 12) are unaffected; O-R10 consensus-before-arbitration remains binding.
- Registry propagation: P-R5 row added to `DECOR.md`; disposition recorded at `CHARTER_EVALUATION.md` §16; the session-log status line is updated (P2 COMPLETE; xm8 scheduling recorded; P3 commenced).

**Next step (authority-gated):** P3 execution under P-R5's governing set (Batch P charter; DECOR-X.9.1; existing authority grants; standing constraints; residual discipline) — the P3 execution record will be captured in §9.2. No authority beyond P3 is granted by P-R5.

---

### 9.2 P3 execution record — CLI persistence, trace retrieval, verbose/debug characterisation (2026-10-12)

**P-R6 — Batch P P3 design rulings received (captured verbatim)**

Following P-R5's P3 commencement authorisation, four design rulings and an additional constraint were received from the tech lead (figurativelycthulhu), delivered together and recorded here as P-R6 (design decisions D3–D6 plus the additional constraint). Captured verbatim; no wording is paraphrased, reordered, or summarised — including the as-received repetition in D5's rationale and its as-received spelling. Ruling ID assigned executor-side per the DECOR.md L18 renumberability note; no standing-rule IDs are minted.

**D3** (verbatim):

```text
D3
Both authorised.

Rationale:
The flag is the retrieval mechanism.

The artefact is the evidence object.

A retrieval mechanism without an
artefact doesn't close the trace-hash
↔ trace-content gap.

An artefact without a retrieval
mechanism leaves usability weak.
```

**D4** (verbatim):

````text
D4
Default deterministic artefact location
plus optional user-specified path.

Specifically:
```
Default behaviour
=
works without additional arguments

Override behaviour
=
allows operator control
```
I would not place operational traces under:

tests/results/

because those are governance artefacts.

Instead I'd prefer a dedicated runtime output location, something conceptually like:

outputs/traces/

or whatever aligns with existing repository conventions.

The important distinction is:

Runtime evidence
≠
Test evidence

The latter may later copy or reference the former.
````

**D5** (verbatim):

```text
D5
P3 evidences retrieval through the
in-repo CLI surface.
Installed reachability remains a P4
responsibility.

Rationale:  To ensure proper worketream surfacing we need to keep these separate:
P3 proves:

A cluster CLI run produces
retrievable evidence.

P4 proves:

The installed surface exposes
the same capability.P3 proves:

A cluster CLI run produces
retrievable evidence.

P4 proves:

The installed surface exposes
the same capability.
```

**D6** (verbatim):

```text
D6
Attempt evidential resolution first.
Only invoke the recorded A3.3 bound
if evidence cannot be obtained.

Preferred order:
1. Determine if verbose exists
2. Determine if debug exists
3. Characterise behaviour
4. Record findings

Only if genuine evidence cannot be obtained should the recorded bound be exercised.

Additional Constraint:
trace retrieval shall be driven by trace-hash identity, preserving the trace-hash ↔ trace-content chain.

Retrieval must be trace-hash-driven.
```

Disposition mapping:

| Element | Disposition |
|---|---|
| D3 (both surfaces authorised) | **APPLIED** — the `--output`-class retrieval flag AND the per-run trace artefact are both in P3 scope: the flag is the retrieval mechanism; the artefact is the evidence object; together they close the trace-hash↔trace-content gap. |
| D4 (artefact location) | **APPLIED** — default deterministic location (works without additional arguments) plus optional user-specified path (operator control). Operational traces are NOT placed under `tests/results/` (governance artefacts); a dedicated runtime output location aligned with existing repository conventions is used — the concrete location decision is recorded in the execution record below. Runtime evidence ≠ test evidence; test evidence may later copy or reference runtime evidence. |
| D5 (workstream separation) | **APPLIED** — P3 evidences retrieval through the in-repo CLI surface; installed reachability remains P4's responsibility: P3 proves a cluster CLI run produces retrievable evidence; P4 proves the installed surface exposes the same capability. |
| D6 (verbose/debug) | **APPLIED** — evidential resolution first, in the ruled order (1. determine if verbose exists; 2. determine if debug exists; 3. characterise behaviour; 4. record findings); the recorded A3.3 bound is exercised only if genuine evidence cannot be obtained. |
| Additional Constraint (hash-driven retrieval) | **BINDS the retrieval design** — trace retrieval shall be driven by trace-hash identity, preserving the trace-hash↔trace-content chain; retrieval must be trace-hash-driven. |

Posture notes:

- D2 (P-R4) is unaffected: CLI command handlers construct no transports — the P3 in-repo CLI bare run executes the deterministic governed route; provider-backed persistence evidence is taken at the runtime level (fixture-transport tests) per the evaluation's ordering rationale ("evidence persistence is proven against provider-backed runs (not deterministic-only)"), with no CLI transport wiring. Evidenced in the execution record below.
- P-R5's governing set for P3 is unchanged; D3–D6 and the Additional Constraint bind the design inside it.
- Registry propagation: P-R6 row added to `DECOR.md`; the charter-level P3 disposition follows the §15 precedent with the execution record in this subsection.

**Execution record:**

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture and PC3):

- **P-R5** — commencement of P3 authorised; P3 scope "CLI persistence, trace retrieval, verbose/debug characterisation"; governing set: the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; "No authority is granted beyond P3 by this ruling." (verbatim §9.1; DECOR.md P-R5 row).
- **P-R6** — the P3 design rulings D3–D6 plus the Additional Constraint (verbatim above; DECOR.md P-R6 row): D3 (both the retrieval flag and the per-run trace artefact), D4 (default deterministic artefact location + optional user-specified path; never under tests/results/), D5 (P3 evidences through the in-repo CLI surface; installed reachability is P4's), D6 (evidential verbose/debug resolution first; A3.3 bound only if genuine evidence cannot be obtained), and the Additional Constraint (retrieval must be trace-hash-driven, preserving the trace-hash ↔ trace-content chain).
- Charter §6.3 (CLI persistence, trace retrieval, verbose/debug characterisation — per-run evidence retrievable; Q7 verbose/debug half resolved evidentially or explicitly bounded, CS3; DECOR.md routed-items row 3 locator); `CHARTER_EVALUATION.md` §8 row P3 (work unit + exit evidence: "bare published-CLI run yields retrievable per-run evidence; verbose/debug characterisation record or explicit bound"); §9 PC3. Work-unit authority is "None new (A3.3 bounding disposition recorded)" — the CLI persistence surface change is the adopted charter §6.3 work unit itself under the tranche's recorded authority.
- Standing pauses/postures untouched: "no ADR-RX-01 implementation" in force (not lifted); protected-area rules per interview item 12 — the artefact location is a NEW runtime-output location (`outputs/traces/`), not a protected area; O-R10 untouched (no arbitration work).

**Surface change (before/after):**

1. `chorais/cli/cognition_integration.py`:
   - **BEFORE**: `run_cognition_delegation` built `CognitionEngineRuntime()` inline and returned `(response, response_envelope)` only; the response envelope carried the trace-hash references (envelope `trace_hash`; the engine trace canonical hash as `payload.traces[0]`) with NO content access; the CLI emitted the envelope in the requested format; no per-run artefact existed (Batch-O assessment §7 item 1: "a bare CLI run produces no per-run trace file"); no retrieval mechanism existed.
   - **AFTER**: (a) the core gains the optional `trace_collector` out-parameter — when provided, the engine's finalised deterministic trace is exported through the engine's own public `finalize` API (`_export_engine_trace`; trace flow remains authoritative and centralised, P-R4 D1; the collector only reads); absence of the collector (every non-CLI caller, including ChorusExecutor) preserves the path exactly — pinned: the response payload, envelope trace hash and envelope id are identical with and without the collector. (b) `persist_run_trace_artefact` — the D3 evidence object: the REAL response envelope as received (R1 — no re-wrapping) plus the exported engine trace content, both chains verified from the content at write time, with loud failure BEFORE persistence on any chain break; default D4 location `outputs/traces/<execution_id>.json` (path-safe execution id enforced) plus the `--trace-out` operator override. (c) `retrieve_run_trace_artefact` + `handle_cognition_trace` — the `--trace-hash`-driven retrieval mechanism: matches the recorded engine/envelope trace hashes, RE-verifies both chains from the stored content (recorded chain booleans are never trusted; the engine chain must also agree with the reference carried on the stored response — the full chain, end to end), loud failure on no-match/ambiguity/broken chain (ambiguity never silently resolved; content never emitted unverified). (d) Registration: `--trace-out` on `cognition run`; the new `cognition trace` subcommand; dispatch in `handle_cognition_command`; the module docstring records the P3 authority.
2. `chorais/cli/cognition_commands.py`:
   - **BEFORE**: `handle_cognition_file_run` delegated the file's content and emitted the envelope; no artefact.
   - **AFTER**: the shared handler persists the same per-run artefact (default location; the retained unwired alternate parser is unchanged — no `--trace-out` there, so the getattr default applies); `persist_run_trace_artefact` import added; a truthful type-annotation correction on the retained unwired `setup_cognition_commands` (it receives the subparsers action, not a parser — annotation only, no behaviour change).
3. `.gitignore`:
   - **BEFORE**: no runtime-evidence location ignored.
   - **AFTER**: `outputs/traces/` ignored as generated runtime evidence (D4: runtime evidence ≠ test evidence; `tests/results/` remains tracked).
4. **No engine files touched**: `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/trace/engine.py` — unchanged; both chains are read and recomputed through public APIs, never redefined.

**Implementation notes (recorded):**

- Two hashes, one chain discipline: the response-envelope `trace_hash` is sha256 of the envelope payload (`_delegation_response_envelope`), and the engine trace canonical hash is sha256 of the canonical event stream (`DeterministicTraceEngine.finalize`), carried on the response as `payload.traces[0]`. The artefact records BOTH and retrieval re-verifies BOTH from stored content — the Additional Constraint's trace-hash ↔ trace-content chain holds end to end (requested hash → stored content → stored response reference).
- Deterministic pre-implementation probe (recorded evidence): a deterministic cluster run through the engine recorded 14 trace events (validate_input → cluster admissibility → pre-hooks → memory → pre-behaviour ×2 → execute_personas ×2 → epistemic → weights → consensus → metadata → cluster execution → governance); the re-finalised engine trace hash equaled `payload.traces[0]`; the recomputed envelope payload hash equaled the envelope `trace_hash`.
- **D4 concrete location decision** (recorded per the ruling): the repository carries NO pre-existing `outputs/` convention, so the ruling's conceptual name is adopted — `outputs/traces/` under the repository root (module-derived `REPO_ROOT`), gitignored as generated runtime evidence; test evidence remains under tracked `tests/results/` (runtime evidence ≠ test evidence; test evidence may later copy or reference runtime evidence). Installed-surface root resolution is P4 scope (D5).
- D2 compliance: the CLI command handlers construct no transports (the collector is a read-only trace out-parameter, not a transport); no CLI Mode B work performed; no ECOS-routed work absorbed. The provider-backed persistence loop is proven at the RUNTIME level with a fixture transport (the evaluation ordering rationale — evidence persistence proven against provider-backed runs, not deterministic-only).
- D5 compliance: all evidence is taken through the in-repo CLI surface (the real `_build_parser()` grammar drives handler invocation in the P3 tests); installed reachability is untouched (P4's responsibility).
- D6 compliance: the evidential resolution is completed (steps 1–4) and the A3.3 bound is NOT exercised — record at `tests/results/HITL-3/Batch-P/p3-verbose-debug-characterisation.md`; parser-introspection pins in the P3 suite.
- Pin amendments (subjects preserved): `tests/test_hitl_3_batch_o_o1_cluster_executor.py` and `tests/integration/test_hitl_3_batch_m_s7_cli_mode_b_integration.py` gained an autouse fixture redirecting the P3 default artefact store to tmp — the handlers now persist by default (D4), so the success-path pins redirect the runtime-evidence store to stay hermetic; no asserted subject changed. The M-S7 dark failure-path tests never reach persistence (failures raise before the persist act) and were not touched.
- No live-provider crossing was executed in P3: none is required — the provider-backed persistence loop is proven at runtime level with fixture transports, and the P2 live crossing stands (the recorded Ollama endpoint is unavailable per the operator's standing notification; skipped stays skipped — PR4 discipline held).

**Work-unit artefacts:**

- Code: `chorais/cli/cognition_integration.py`; `chorais/cli/cognition_commands.py`; `.gitignore`.
- New work-unit test: `tests/test_hitl_3_batch_p_p3_cli_trace_persistence.py` — 19 tests: the bare published-CLI cluster run persists the default artefact with both chains verified (the PC3 target); `--trace-out` override (D4); artefact envelope verbatim (R1); retrieval by engine trace hash and by envelope trace hash with re-verification (Additional Constraint); text emission chain+event report; unknown-hash loud failure; ambiguity loud failure; tampered engine trace content refused; tampered envelope content refused; persona artefact honest absent engine chain + envelope-hash retrieval; file-run handler persistence; path-unsafe execution-id rejection; provider-backed collector at runtime level (fixture transport); provider-backed artefact persists and retrieves; ChorusExecutor surface writes no artefact; core response identical with and without collector; D6 parser-introspection ×2.
- Pin amendments: O1 + M-S7 integration (autouse store redirect; subjects preserved, above).
- Evidence artefacts: `tests/results/HITL-3/Batch-P/p3-cli-trace-persistence-pytest.txt` (P3 suite: 19 passed); `p3-cluster-regression-pytest.txt` (O1 + O2 + O3 + O4 + P1 + P2 + M5S2 + M-S7 integration + M-S7 dark: 124 passed, 1 skipped — the P2 live gate; skipped stays skipped); `p3-xm8-residual-posture-pytest.txt` (residual posture observation, below); `p3-verbose-debug-characterisation.md` (the D6 evidential record, above).

**not_touched:**

- `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/trace/engine.py` — engine internals and the trace engine: unchanged (chains read/recomputed through public APIs; no behavioural modification).
- `cognition/governance/arbiter.py`, `cognition/cluster/model.py` — the P-R2 docstring files were not touched; no first contact arose in P3.
- Deterministic route internals, the M.5.3 persona provider path, and the single-sourced M-S9 refusal semantics — unchanged (pinned green in the regression slice).
- `chorais/runtime/chorus_executor.py` — unchanged in P3 (the P1/P2 surface; non-interference pinned: no artefact is written by the runtime surface).
- CLI Mode B — no CLI Mode B work performed (D2); no ECOS-routed work absorbed (D2).
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (no ADR activity authorised; the standing pause remains in force; the interview item 6 design-documentation permission was not needed — the characterisation record lives in `tests/results/` as evidence).
- xm8 lockdown manifest — untouched (P-S3 posture: OPEN/TRACKED/OWNED/VISIBLE; owning-authority identity UNKNOWN, never silently resolved; P-R5: no re-freeze during P3/P4).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).

**Residuals:**

- xm8 interaction (recorded, not reconciled): P3 touched none of the manifest-frozen files. Post-P3 observation (`p3-xm8-residual-posture-pytest.txt`): the manifest-mismatch subfailure set is UNCHANGED in membership from the P1/P2 observations — `chorais/governance_metadata_family.py`, `chorais/runtime/chorus_executor.py`, `chorais/runtime/persona_executor.py`, and the three chord generated parser files (the pre-existing entry-baseline R1 set). No new mismatch arose. The residual remains under the P-S3 posture — surfaced, highlighted, attributable to the manifest-owning authority, and visible in validation outputs — never silently corrected, silently ignored, or silently removed; per P-R5 the manifest is NOT re-frozen during P3/P4 (review/correction/re-freeze is the late-stage provenance activity immediately prior to reconciliation).
- Full-suite residuals R1–R3 — unchanged (xm8 as above; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure; destinations per Decision 2 / the Batch P reconciliation inventory).

**P3 status:** execution complete — CLI persistence (default deterministic artefact working without additional arguments + the `--trace-out` operator override), trace retrieval (`cognition trace --trace-hash` with both chains re-verified from stored content before emission), and the verbose/debug characterisation record (evidential; the A3.3 bound not exercised) implemented under P-R5/P-R6 with the act's own authority confirmation recorded here; §9 PC3's closure target is evidenced (a bare published-CLI cluster run yields retrievable per-run evidence — trace content — with the trace-hash ↔ trace-content chain verified end to end). Acceptance of the P3 record remains a tech-lead decision per normal governance control (P-R5: "No authority is granted beyond P3 by this ruling"; Batch-O O-R12 precedent). P4 (packaging & installed reachability) is next in the recorded expected sequence and awaits separate commencement authority — this session does not self-commence P4.

---

## 10. Work Session 3 — P3 Acceptance and P4 Commencement (2026-10-12)

### 10.1 Tech-lead ruling received (captured verbatim)

A seventh ruling was received from the tech lead (figurativelycthulhu). Captured verbatim; no wording is paraphrased, reordered, or summarised. Ruling ID assigned executor-side per the DECOR.md L24 renumberability note; no standing-rule IDs are minted.

**P-R7 — Batch P Work Session 3 Authority** (verbatim):

```text
Batch P Work Session 3 Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The P3 execution record is accepted.

The recorded evidence demonstrates:

- trace-hash-driven retrieval

- persistence of per-run trace artefacts

- retrieval of trace content from
  recorded trace identity

- preservation of the existing
  execution chain and governance
  controls

- evidential resolution of the
  verbose/debug observability question

Disposition:

P3 COMPLETE

The use of:

outputs/traces/

as the default runtime evidence location
is accepted.

Rationale:

Runtime evidence and test evidence are
distinct artefact classes.

The optional user-directed output path
remains available.

The xm8 residual remains governed under
the existing:

OPEN
TRACKED
OWNED
VISIBLE

posture.

No additional disposition is created.

P4 Commencement Authority

P4 is authorised to commence.

Scope:

Packaging and installed reachability.

Objectives:

- package cognition* surfaces
- evidence installed-script execution
- demonstrate installed reachability
- preserve previously-evidenced Batch P
  capabilities

Execution remains bounded by:

- Batch P charter
- DECOR-X.9.1
- existing authority grants
- standing constraints
- residual discipline

No authority beyond P4 is granted by
this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P3 execution record acceptance | **RESOLVED by P-R7** — the §9.2 status's reserved tech-lead decision is exercised: the record is accepted, with its five evidenced demonstrations (trace-hash-driven retrieval; persistence of per-run trace artefacts; retrieval of trace content from recorded trace identity; preservation of the existing execution chain and governance controls; evidential resolution of the verbose/debug observability question). Disposition recorded in the ruling: **P3 COMPLETE**. PC3's evidence package is accepted as recorded; formal PC3 disposition remains a reconciliation act. |
| D4 concrete location decision | **ACCEPTED** — "The use of: outputs/traces/ as the default runtime evidence location is accepted." (rationale verbatim: "Runtime evidence and test evidence are distinct artefact classes."; "The optional user-directed output path remains available."). The §9.2 recorded D4 concrete location decision stands as accepted. |
| xm8 residual | **Posture unchanged** — the residual remains governed under the existing OPEN / TRACKED / OWNED / VISIBLE posture; "No additional disposition is created."; per P-R5 the manifest is not re-frozen during P3/P4 — review/correction/re-freeze remains the late-stage provenance activity immediately prior to reconciliation. |
| P4 commencement | **AUTHORISED** — activation-sequence step 4 (`CHARTER_EVALUATION.md` §8) is active. P4 scope named explicitly by the ruling: "Packaging and installed reachability." Objectives (verbatim): "- package cognition* surfaces / - evidence installed-script execution / - demonstrate installed reachability / - preserve previously-evidenced Batch P capabilities". Execution bounded by the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; "No authority beyond P4 is granted by this ruling." |
| Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) | **Unchanged — still open.** Neither is addressed by P-R7; no P-S4–P-S8 IDs are minted. |

Posture notes:

- P-R7's governing set for P4 (the Batch P charter; DECOR-X.9.1; existing authority grants; standing constraints; residual discipline) is the execution frame for the P4 act to be recorded in §10.2; the act's record will cite its own authority confirmation at execution.
- P-R7 modifies no standing pause: "no ADR-RX-01 implementation" remains in force (not lifted); protected-area rules (interview item 12) are unaffected; O-R10 consensus-before-arbitration remains binding.
- Registry propagation: P-R7 row added to `DECOR.md`; disposition recorded at `CHARTER_EVALUATION.md` §18.

**Next step (authority-gated):** P4 execution under P-R7's governing set (the Batch P charter; DECOR-X.9.1; existing authority grants; standing constraints; residual discipline); the P4 execution record is captured in §10.2. No authority beyond P4 is granted by P-R7.

---

### 10.2 P4 execution record — packaging & installed reachability (2026-10-13)

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture and PC4):

- **P-R7** — P4 commencement authorised; P4 scope "Packaging and installed reachability"; objectives verbatim: "- package cognition* surfaces / - evidence installed-script execution / - demonstrate installed reachability / - preserve previously-evidenced Batch P capabilities"; governing set: the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; "No authority beyond P4 is granted by this ruling." (verbatim §10.1; DECOR.md P-R7 row).
- Charter §6.4/§11.4 locator (charter §8 row P4 work unit: "Add `cognition*` to `[tool.setuptools.packages.find] include`; evidence installed-script execution of the cognition CLIs"; authority "None new"; exit evidence "Packaging evidence; installed-script reachability evidence"); `CHARTER_EVALUATION.md` §8 row P4; §9 PC4. The §18 commencement disposition records the P-R7 ruling's mapping.
- Standing pauses/postures untouched: "no ADR-RX-01 implementation" in force (not lifted); protected-area rules per interview item 12; O-R10 untouched (no arbitration work); xm8 residual under the P-S3 posture with the P-R5 scheduling discipline (no re-freeze during P3/P4).

**Surface change (before/after):**

1. `pyproject.toml`:
   - **BEFORE**: `[tool.setuptools.packages.find] include = ["chord*", "chorais*", "sutarti*", "ensemble*"]` — the cognition package was NOT packaged (Batch-O assessment §11.8 gap; charter §4 L56): the installed distribution lacked the engine package, so the declared `cognition`/`cognition-ui` console scripts failed on import when installed; installed reachability was INFERRED, not evidenced.
   - **AFTER**: `include = ["chord*", "chorais*", "cognition*", "sutarti*", "ensemble*"]` — the five published surfaces are exactly chord, chorais, cognition, ensemble, sutarti (pinned); the wheel carries `cognition/` (222 entries) with the declared console scripts `cognition`/`cognition-ui` (and `chorais`) in `entry_points.txt`.
2. `chorais/cli/cognition_integration.py`:
   - **BEFORE**: `DEFAULT_TRACE_DIR = REPO_ROOT / "outputs" / "traces"` with `REPO_ROOT = Path(__file__).resolve().parents[2]` — in a non-editable installed distribution that root resolves to site-packages, so the D4 default runtime-evidence store would be written INSIDE site-packages (the P3 execution record declared installed-surface root resolution as P4 scope, D5).
   - **AFTER**: `DEFAULT_TRACE_DIR = Path.cwd() / "outputs" / "traces"` — the accepted D4 location NAME is unchanged; only the root derivation changes: the store is rooted at the operator's working directory, matching `build_runtime_hub()`'s existing cwd workspace-overlays convention; in-repo runs from the repository root resolve to the identical path as before (cwd == repo root). `REPO_ROOT` remains module-derived and still serves the engine's `repo_root` fallback in `run_cognition_delegation` (stdlib resolution falls back to cwd / `CHORAIS_STD_DIR` per the `cognition/registry/resolve.py` loader contract — unchanged). The module docstring/comments record the P4 rationale.
3. **No engine files touched**: `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/trace/engine.py` — unchanged; no behavioural modification anywhere in the engine.

**Implementation notes (recorded):**

- **Offline wheel build**: `setuptools.build_meta.build_wheel` invoked directly (PEP 517 backend, no build isolation; setuptools 80.10.2 + wheel 0.47.0 + packaging 26.3 served from the local uv cache; NO network access at any step). Result: `chorus_runtime-0.1.0-py3-none-any.whl` (2,837,862 bytes; 1,158 entries; `cognition/` 222 entries; top-level packages chorais, chord, cognition, ensemble, sutarti).
- **Fresh-venv install**: `uv venv` (CPython 3.12.13) + `uv pip install --offline --no-deps` of the built wheel ("+ chorus-runtime==0.1.0 (from file:///tmp/p4-wheelhouse/…)"), with the declared runtime dependency closure (antlr4-python3-runtime 4.13.2, bcrypt 5.0.0, cryptography 46.0.7, fastapi 0.141.1, httpx 0.28.1, pyyaml 6.0.3, uvicorn 0.53.0, zstandard 0.25.0 + transitives) copied from the development environment's site-packages — the uv cache lacked platform-matching wheels for the binary dependencies and no network was available; the dependency provenance is recorded in the evidence file. The development environment's editable chorus-runtime install and dev tooling were NOT copied. The development `.venv` itself was not modified.
- **D5 discharged**: the installed surface exposes the same capability P3 evidenced in-repo — the installed `chorais cognition run` executed the governed deterministic cluster path end to end from a NON-REPOSITORY cwd (14 governed trace events; both chains verified from content at write time), persisted the per-run artefact under the cwd-rooted default store `<cwd>/outputs/traces/`, and the installed `cognition trace --trace-hash` retrieved the SAME artefact by BOTH trace hashes the run itself published (envelope stdout `trace_hash`; `payload.traces[0]`) with both chains re-verified from stored content before emission (trace-hash-driven per the P-R6 Additional Constraint — no filesystem peeking to obtain the hash). Bare `cognition --help` and `cognition-ui --help` exit 0. Recorded in `tests/results/HITL-3/Batch-P/p4-installed-reachability.txt`.
- **D2 compliance**: no CLI transport wiring performed; no CLI Mode B work; no ECOS-routed work absorbed. The installed evidence run exercised the transport-absent deterministic governed path (D2: absence of transport preserves the deterministic path); the P2 live crossing stands as recorded and was not re-run (the recorded Ollama endpoint remains unavailable per the operator's standing notification; skipped stays skipped — PR4 discipline).
- **`cognition/prompt_builder/verification.txt`** (the only non-.py file under cognition/): referenced by NO cognition module (grep: no matches) — it is not runtime-loaded data, so no package-data declaration was added; recorded here so the packaging decision stays visible (never silently).
- **Observed parser behaviour (not a packaging defect)**: the bare `cognition` CLI defines no `--version` flag (`cognition --version` exits 2: "unrecognized arguments"); its `--help` output carries the standard versioning flag set, so installed-script reachability for the bare surface is evidenced by `--help` (exit 0) plus the declared entry point import (`IMPORTS_OK`). Recorded to keep the observation visible.
- **Evidence-recapture event (recorded)**: the first P4-suite draft included an `importlib.reload`-based functional derivation pin; reload rebinds the module's function objects and broke the M-S7 one-implementation identity pin (`test_one_implementation_across_mode_b_surfaces` — 1 failed in the first regression capture). The reload pin was REPLACED by a source pin (the behavioural proof of the cwd-rooted store is carried by the installed-reachability evidence), and BOTH evidence files were re-captured on the final test code — nothing is recorded as passed without execution on the final code.

**Work-unit artefacts:**

- Code: `pyproject.toml`; `chorais/cli/cognition_integration.py`.
- New work-unit test: `tests/test_hitl_3_batch_p_p4_packaging_reachability.py` — 6 tests: the `cognition*` include pin; the five-surfaces include-list pin (no test/fixture/archive leakage); the declared cognition/cognition-ui/chorais console scripts; the publishable package layout; the derivation source pin (module-derived engine `REPO_ROOT` + cwd-rooted `DEFAULT_TRACE_DIR`); the P3 persistence/retrieval surface preservation pin.
- Evidence artefacts: `tests/results/HITL-3/Batch-P/p4-installed-reachability.txt` (the full installed-reachability capture: build, install, governed run, both-hash retrieval, bare scripts, PC4 work-unit disposition); `p4-packaging-pytest.txt` (P4 suite: 6 passed); `p4-cluster-regression-pytest.txt` (O1 + O2 + O3 + O4 + P1 + P2 + P3 + P4 + M5S2 + M-S7 integration + M-S7 dark: 132 passed, 1 skipped — the P2 live gate; skipped stays skipped); `p4-xm8-residual-posture-pytest.txt` (residual posture observation, below).

**not_touched:**

- `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/trace/engine.py` — engine internals and the trace engine: unchanged.
- `cognition/governance/arbiter.py`, `cognition/cluster/model.py` — the P-R2 docstring files were not touched; no first contact arose in P4.
- Deterministic route internals, the M.5.3 persona provider path, and the single-sourced M-S9 refusal semantics — unchanged (pinned green in the regression slice).
- `chorais/runtime/chorus_executor.py` — unchanged in P4 (the P1/P2 surface; non-interference pinned in the regression slice).
- CLI Mode B — no CLI Mode B work performed (D2); no ECOS-routed work absorbed (D2).
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (no ADR activity authorised; the standing pause remains in force; the interview item 6 design-documentation permission was not needed — the packaging evidence lives in `tests/results/`).
- xm8 lockdown manifest — untouched (P-S3 posture: OPEN/TRACKED/OWNED/VISIBLE; owning-authority identity UNKNOWN, never silently resolved; P-R5: no re-freeze during P3/P4).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).

**Residuals:**

- xm8 interaction (recorded, not reconciled): P4 touched none of the manifest-frozen files. Post-P4 observation (`p4-xm8-residual-posture-pytest.txt`): the manifest-mismatch subfailure set is UNCHANGED in membership from the P1/P2/P3 observations — `chorais/governance_metadata_family.py`, `chorais/runtime/chorus_executor.py`, `chorais/runtime/persona_executor.py`, and the three chord generated parser files (the pre-existing entry-baseline R1 set). No new mismatch arose. The residual remains under the P-S3 posture — surfaced, highlighted, attributable to the manifest-owning authority, and visible in validation outputs — never silently corrected, silently ignored, or silently removed; per P-R5 the manifest is NOT re-frozen during P3/P4 (review/correction/re-freeze is the late-stage provenance activity immediately prior to reconciliation).
- Full-suite residuals R1–R3 — unchanged (xm8 as above; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure; destinations per Decision 2 / the Batch P reconciliation inventory).

**P4 status:** execution complete — the packaging gap is closed (`cognition*` included; the offline-built wheel carries `cognition/` with the declared console scripts) and installed reachability is evidenced (the installed `chorais cognition run` executed the governed cluster path end to end from a non-repository cwd with the artefact persisted cwd-rooted; the installed `cognition trace` retrieved the same evidence by both published trace hashes with both chains re-verified; the bare `cognition`/`cognition-ui` scripts execute) under P-R7 with the act's own authority confirmation recorded here; §9 PC4's closure target is evidenced. Acceptance of the P4 record remains a tech-lead decision per normal governance control (P-R7: "No authority beyond P4 is granted by this ruling"; Batch-O O-R12 precedent). P5 (capability re-assessment) is next in the recorded expected sequence and awaits separate commencement authority — this session does not self-commence P5.

---

## 11. Work Session 4 — P4.5 Chord Reference Corpus (2026-10-13)

### 11.1 Tech-lead directive received (captured verbatim)

An eighth ruling was received from the tech lead (figurativelycthulhu) — a tech-lead-directed addition to the approved ordering, received between P4 execution (§10.2) and P5 commencement. Captured verbatim; no wording is paraphrased, reordered, or summarised. Ruling ID assigned executor-side per the DECOR.md L24 renumberability note; no standing-rule IDs are minted. The directive was received via the operator channel WITHOUT a signature block — this capture records the text exactly as received and invents no signature line; the authority line of record is the operator channel itself (figurativelycthulhu, Tech Lead). P4.5 is bounded by its own stated constraints (regression corpus assets only; no grammar changes; no capability changes) and does not alter the approved ordering's PC1–PC7, the P-R5 recorded expected sequence, or the standing authority boundaries — acceptance of the P4 record and commencement of P5 each remain separate tech-lead decisions.

**P-R8 — P4.5 HITL-3 Chord Reference Corpus** (verbatim; no signature block present in the received text):

```text
P4.5

HITL-3 Chord Reference Corpus

Purpose:

Create tranche-representative Chord
fixtures for Batches L, M, N, O, and P.

For each Batch create one or more chord files under tests/fixtures

The fixtures shall:

- parse successfully
- generate IR successfully
- represent tranche capabilities
- act as regression fixtures
- act as language-evolution sentinels

The fixtures should be representative
working examples rather than synthetic
minimal snippets.

Each fixture should include a short
provenance note explaining:

- tranche represented
- capability represented
- expected parser/IR invariants

This activity creates regression
corpus assets only.

No grammar changes are authorised.
No capability changes are authorised.
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P4.5 directive (Chord Reference Corpus) | **RECEIVED — commences under its own text** — a tech-lead-directed addition between P4 and P5 (the directive itself directs the activity: "Create tranche-representative Chord fixtures for Batches L, M, N, O, and P."); this is not a self-commenced work unit. Execution record: §11.2. Charter-level disposition: `CHARTER_EVALUATION.md` §20 (combined commencement+execution section, §13/§15 precedent). Registry propagation: P-R8 row + note added to `DECOR.md`. |
| Corpus bounds (from the directive itself) | **BINDING** — "This activity creates regression corpus assets only." The permitted surface is: chord fixture files under `tests/fixtures/`, a corpus regression test, evidence under `tests/results/HITL-3/Batch-P/`, and these records. "No grammar changes are authorised" — `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/` (incl. generated parser files) untouched. "No capability changes are authorised" — no engine/behaviour surface touched (`cognition/`, `chorais/` runtime, packaging). |
| Fixture requirements (verbatim) | The fixtures shall: "- parse successfully / - generate IR successfully / - represent tranche capabilities / - act as regression fixtures / - act as language-evolution sentinels". "The fixtures should be representative working examples rather than synthetic minimal snippets." "Each fixture should include a short provenance note explaining: - tranche represented - capability represented - expected parser/IR invariants." |
| P4 acceptance / P5 commencement | **Unchanged — both remain separate tech-lead decisions.** P4.5 does not accept the P4 record and does not self-commence P5; the P-R5 recorded expected sequence now reads P4 → P4.5 (this directive) → P5 → xm8 Manifest Review and Provenance Freeze → Reconciliation → Ratification → Closure (P4.5 inserted by directive; the recorded tail sequence is untouched). |
| xm8 residual | **Posture unchanged** — OPEN / TRACKED / OWNED / VISIBLE; P4.5 touches none of the manifest-frozen files (corpus assets only); per P-R5 the manifest is not re-frozen during P3/P4 and the late-stage provenance activity remains scheduled immediately prior to reconciliation. |
| Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) | **Unchanged — still open.** Neither is addressed by P-R8; no P-S4–P-S8 IDs are minted. |
| "no ADR-RX-01 implementation" / protected areas | **Unchanged** — the standing pause remains in force (not lifted); no ADR activity authorised; docs/design writes remain permitted only per interview item 12 and were not exercised by P4.5 (the corpus provenance notes live in the fixtures and records). |

Posture notes:

- P-R8's governing set for the P4.5 act: the directive's own bounds (regression corpus assets only; no grammar changes; no capability changes), the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; the act's record (§11.2) cites its own authority confirmation at execution.
- Batches L, M, N, O, and P are represented by fixtures that mirror the parse → IR → validate → effective-IR pipeline of the existing stdlib regression suite (`tests/unit/test_stdlib_regression_suite.py`), so the corpus inherits the certified pipeline's own validity discipline.

**Next step:** P4.5 execution under P-R8's bounds; the execution record is captured in §11.2.

---

### 11.2 P4.5 execution record — Chord Reference Corpus (2026-10-13)

**Authority at execution:** P-R8 (§11.1 — the tech-lead-directed addition received without a signature block; this act's authority confirmation is the directive's own bounds, recorded verbatim above). Executed under: P-R8's stated bounds (regression corpus assets only; no grammar changes; no capability changes), the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline.

**Corpus created:** five fixtures — one or more per directed Batch, one per Batch here — under `tests/fixtures/hitl_3/reference_corpus/batch_{l,m,n,o,p}/`, each a representative working example (complete declarations with realistic field populations; the corpus suite pins a 40-line floor against minimal snippets) carrying a provenance note in the fixture itself (the grammar's ratified comment family — `//` line and `/* */` block — supports per-fixture notes; per DECOR.md L101 exit expectation "fixtures under tests/fixtures/<purpose>/"):

- `batch_l/domain_remediation_contract_stabilisation.chord` — **Batch L — Domain Remediation & RC Stabilization**: the unified persona declaration form (`persona > DomainAuditor@1.0` with `cognition` + `config` sections) — the surface whose persona metadata → file IR → effective IR → runtime envelope flow the L-R1 hybrid replay reference contract validates end to end.
- `batch_m/grammar_unification_ir_pipeline.chord` — **Batch M — Grammar Unification & Unified IR Pipeline**: split persona and cluster declaration pairs (M.2 collation into single IR records), the M.1-ratified number-literal superset including the `5e-1` exponent form, both comment styles of the ratified comment family, and boolean-literal fields (C-5).
- `batch_n/production_governed_cognition.chord` — **Batch N — Production Cognition Materialisation**: a governed persona (`GovernedEvaluator@1.0`) whose governance boundaries, consensus thresholds, and metadata requirements (include_confidence / include_dissent) mirror the envelope fields the N2 ingress authorship writes and the X.9 provider gate enforces.
- `batch_o/cluster_materialisation_consensus.chord` — **Batch O — Cluster Materialisation & Execution**: two member personas (`EvidenceAnalyst@1.0`, `HypothesisResearcher@1.0`) plus the coordinating consensus cluster (`DeliberationCouncil@1.0`) carrying vote/dissent casting, weighted vote rules, veto/dissent thresholds, weighted-majority aggregation, fan-out io multiplicity, and metadata propagation — the declare → route → fan-out → coordinate → forward chain as a declaration.
- `batch_p/governed_cluster_capability_completion.chord` — **Batch P — Governed Cluster Capability Completion**: the full packaging chain — persona (`TraceCourier@1.0`) + cluster (`GovernedDeliberation@1.0`) + assembly (`GovernedClusterRunner@1.0`, `uses` binding the persona and cluster) + chorus (`GovernedClusterSuite@1.0`, assemblies + execution/governance posture) — for the completed governed cluster capability. No provider is declared: provider transport is runtime-carried and optional (P-R4 D2); absence of transport preserves the deterministic path, so the fixture represents the deterministic governed route.

`tests/fixtures/hitl_3/reference_corpus/README.md` documents the layout, per-fixture capability mapping, provenance discipline, and evidence location (a corpus asset under the P-R8 surface).

**Corpus regression suite:** `tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py` — 5 tests: the corpus layout pin (exactly the five directed Batch directories, ≥1 fixture each); the representative-working-example pin (40-line floor per fixture); the provenance-note pin (the three directive-required markers present; the declared tranche bound to the fixture's directory); the certified pipeline per fixture — parse → file IR → IR validate → effective IR build (canonical profile/posture fallback, mirroring `tests/unit/test_stdlib_regression_suite.py`); and the provenance-declared invariant pin (the machine-readable `invariant:` header lines — eight entity-count keys: personas, clusters, assemblies, profiles, postures, expansions, choruses, scenas — asserted against the built file IR; contradictory or missing declarations fail loudly). The declared invariants are what make the fixtures language-evolution sentinels: a grammar or pipeline change that alters entity counts, breaks a declaration form, or breaks uses-reference resolution fails the corpus.

**Grammar-surface finding (recorded, within bounds):** the first draft of the Batch P fixture used the reserved word `deterministic` as a chorus `execution` map key and failed to parse (`mismatched input near 'deterministic' expected '[', '}'` — M.1's field-only reserved-word rule: `deterministic` is field-only reserved and is not a legal map key). The fixture was corrected to `execution_mode: "deterministic"`. This is a fixture-authoring correction to a corpus asset — NOT a grammar change and NOT a capability change; the grammar surface is untouched. The finding is recorded as an observed grammar-surface fact (the sentinel discipline operating on first contact), not silently worked around.

**Fixture sanity gate verification (2026-10-13, recorded):** a chord-sanity failure was reported against `tests/fixtures/hitl_3/reference_corpus/batch_p/governed_cluster_capability_completion.chord`. The report was investigated against the final recorded fixture state and is NOT reproducible: the fixture passes chord-sanity in isolation (both the `scripts/chord-sanity` wrapper and the installed `chord-sanity` entry point), the corpus directory passes **5/5** (default and `--strict`), and the canonical fixture sanity gate `chord-sanity tests/` passes **82/82** (default and `--strict`) — the Batch M.1 baseline 77/77 plus the five P4.5 corpus fixtures, with the batch_p fixture passing in-scan. Exactly one copy of the fixture exists on disk (no stale or duplicate state). The only recorded Batch P fixture state that could produce a per-file chord-sanity failure is the intermediate reserved-word draft recorded above (a parse failure); the report is consistent with a gate run against that intermediate draft, and is not reproducible on the recorded final state. The subsequently received report confirms the diagnosis verbatim: `Type: ParseError` — `Error: [chord.parse_error] mismatched input near 'deterministic' expected '[', '}' at line 567:4` — and line 567:4 in the recorded final fixture is the corrected `execution_mode: "deterministic"` line, the exact site of the recorded correction: the failing scan observed the pre-correction draft. No fixture, grammar, or capability change was required or made; the corpus suite, regression slice, and xm8 posture evidence are unaffected (no fixture or test file changed). The gate run is captured as evidence (`p4-5-chord-sanity-tests-gate.txt`).

**Work-unit artefacts:**

- Corpus assets: the five fixtures + `tests/fixtures/hitl_3/reference_corpus/README.md` (above).
- New work-unit test: `tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py` (5 tests, 25 subtests).
- Evidence artefacts: `tests/results/HITL-3/Batch-P/p4-5-corpus-pytest.txt` (P4.5 corpus suite: **5 passed, 25 subtests passed**); `p4-5-cluster-regression-pytest.txt` (the P4 regression slice — O1 + O2 + O3 + O4 + P1 + P2 + P3 + P4 + M5S2 + M-S7 integration + M-S7 dark: **132 passed, 1 skipped** — the P2 live gate, skipped stays skipped — proving the additive corpus disturbs no evidenced surface); `p4-5-xm8-residual-posture-pytest.txt` (residual posture observation, below); `p4-5-chord-sanity-tests-gate.txt` (fixture sanity gate `chord-sanity tests/`: **82/82 passed** — M.1 baseline 77/77 + 5 corpus fixtures — captured at the 2026-10-13 gate verification, above).

**not_touched:**

- `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/` (incl. the generated parser files) — the grammar surface: unchanged. "No grammar changes are authorised" (P-R8); the corpus exercises the parser read-only.
- `cognition/engine/runtime.py`, `cognition/engine/orchestrator.py`, `cognition/trace/engine.py` — engine internals and the trace engine: unchanged. "No capability changes are authorised" (P-R8).
- `cognition/governance/arbiter.py`, `cognition/cluster/model.py` — the P-R2 docstring files were not touched; no first contact arose in P4.5.
- `chorais/runtime/chorus_executor.py`, `chorais/cli/cognition_integration.py`, `chorais/cli/cognition_commands.py`, `pyproject.toml` — the P1–P4 surfaces: unchanged in P4.5 (non-interference pinned green in the regression slice).
- CLI Mode B — no CLI Mode B work performed (D2); no ECOS-routed work absorbed (D2).
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (no ADR activity authorised; the standing pause remains in force; the interview item 6 design-documentation permission was not needed — the corpus provenance lives in the fixtures and this record).
- xm8 lockdown manifest — untouched (P-S3 posture: OPEN/TRACKED/OWNED/VISIBLE; owning-authority identity UNKNOWN, never silently resolved; P-R5: no re-freeze during P3/P4).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).

**Residuals:**

- xm8 interaction (recorded, not reconciled): P4.5 touched none of the manifest-frozen files (corpus assets are new files; the manifest pins existing files). Post-P4.5 observation (`p4-5-xm8-residual-posture-pytest.txt`): the manifest-mismatch subfailure set is UNCHANGED in membership from the P1/P2/P3/P4 observations — `chorais/governance_metadata_family.py`, `chorais/runtime/chorus_executor.py`, `chorais/runtime/persona_executor.py`, and the three chord generated parser files (the pre-existing entry-baseline R1 set); membership verified identical by direct diff against `p4-xm8-residual-posture-pytest.txt`. No new mismatch arose. The residual remains under the P-S3 posture — surfaced, highlighted, attributable to the manifest-owning authority, and visible in validation outputs — never silently corrected, silently ignored, or silently removed; per P-R5 the manifest is NOT re-frozen during P3/P4 (review/correction/re-freeze is the late-stage provenance activity immediately prior to reconciliation).
- Full-suite residuals R1–R3 — unchanged (xm8 as above; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure; destinations per Decision 2 / the Batch P reconciliation inventory).

**P4.5 status:** execution complete — the reference corpus exists (five tranche-representative fixtures with enforceable provenance invariants, one per directed Batch), the corpus suite is green, the regression slice is unchanged, and the xm8 residual posture is unchanged — all under P-R8 with the act's own bounds recorded at §11.1. Acceptance of the P4.5 record remains a tech-lead decision per normal governance control. P5 (capability re-assessment) remains next in the P-R5 recorded expected sequence and awaits separate commencement authority — this session does not self-commence P5. — **Accepted 2026-10-13 by P-R9 (§12.1).**

---

## 12. Work Session 4 (continued) — P4/P4.5 Acceptance, P5 Commencement, and P5 Execution (2026-10-13)

### 12.1 Tech-lead ruling received (captured verbatim)

A ninth ruling was received from the tech lead (figurativelycthulhu) — the Batch P Work Session 4 Authority, disposing three elements: acceptance of the P4 execution record (§10.2), acceptance of the P4.5 execution record (§11.2), and commencement of P5. Captured verbatim; no wording is paraphrased, reordered, or summarised. Ruling ID assigned executor-side per the DECOR.md L24 renumberability note; no standing-rule IDs are minted. The received text carried a signature block ("Signed: figurativelycthulhu / Tech Lead"), recorded at capture exactly as received. The ruling does not alter the PC1–PC7 closure criteria, the P-R5 recorded expected sequence, or the standing authority boundaries: P5 is bounded by the ruling's own text (no reconciliation, ratification, or closure; "No authority beyond P5 is granted by this ruling"), and standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption) remain open.

**P-R9 — Batch P Work Session 4 Authority** (verbatim; signed):

```text
Batch P Work Session 4 Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The P4 execution record is accepted.

The recorded evidence demonstrates:

- packaging of the cognition*
  surfaces

- installed-script reachability

- installed execution outside the
  repository context

- successful trace persistence and
  retrieval on the installed surface

- preservation of previously
  evidenced Batch P capability

Disposition:

P4 COMPLETE

The use of:

outputs/traces/

as the default runtime evidence
location remains accepted.

The xm8 residual remains governed
under the existing:

OPEN
TRACKED
OWNED
VISIBLE

posture.

No additional disposition is created.

---

The P4.5 execution record is accepted.

The HITL-3 Chord Reference Corpus is
accepted as a standing regression
corpus.

Purpose:

- parse validation
- IR validation
- language-evolution sentinel
- tranche-capability exemplars

Accepted corpus members:

Batch L
domain_remediation_contract_stabilisation.chord

Batch M
grammar_unification_ir_pipeline.chord

Batch N
production_governed_cognition.chord

Batch O
cluster_materialisation_consensus.chord

Batch P
governed_cluster_capability_completion.chord

The recorded grammar-surface finding
is accepted as a corpus-correction
event.

No grammar change was required.

No grammar authority is created by
this ruling.

---

P5 Commencement Authority

P5 is authorised to commence.

Scope:

Batch P Capability Assessment.

Objectives:

- assess realised capability
- reassess the chain question
- evaluate PC1–PC7 posture
- validate provider-backed cluster
  capability claims
- consume the HITL-3 reference corpus
  as supporting evidence

P5 may evaluate:

- P1 outcomes
- P2 outcomes
- P3 outcomes
- P4 outcomes
- P4.5 corpus evidence

P5 shall not perform:

- reconciliation
- ratification
- closure

Those remain later lifecycle stages.

Execution remains bounded by:

- Batch P charter
- DECOR-X.9.1
- existing authority grants
- standing constraints
- residual discipline

No authority beyond P5 is granted
by this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P4 execution record acceptance | **RESOLVED by P-R9** — the §10.2 status note's reserved tech-lead decision is exercised: the record is accepted with its five evidenced demonstrations (packaging of the cognition* surfaces; installed-script reachability; installed execution outside the repository context; successful trace persistence and retrieval on the installed surface; preservation of previously evidenced Batch P capability). Disposition: **P4 COMPLETE**. The outputs/traces/ default runtime-evidence location acceptance is reaffirmed ("remains accepted"). §9 PC4's evidence package is accepted as recorded; formal PC4 disposition remains a reconciliation act. |
| xm8 residual | **Posture unchanged** — OPEN / TRACKED / OWNED / VISIBLE; "No additional disposition is created"; the residual is neither corrected nor ratified by this ruling (its correction-or-ratification-as-recorded-drift destination remains Batch P reconciliation per Decision 2, and the P-R5 late-stage provenance-freeze scheduling stands). The manifest-owning authority identity remains UNKNOWN. |
| P4.5 execution record acceptance | **RESOLVED by P-R9** — the §11.2 status note's reserved tech-lead decision is exercised: the HITL-3 Chord Reference Corpus is accepted **as a standing regression corpus**, with the ruling's four recorded purposes (parse validation; IR validation; language-evolution sentinel; tranche-capability exemplars) and all five corpus members accepted by name. The recorded grammar-surface finding (§11.2) is accepted as a **corpus-correction event** — "No grammar change was required. No grammar authority is created by this ruling." |
| P5 commencement | **AUTHORISED** — activation-sequence step 5 (`CHARTER_EVALUATION.md` §8) is active. P5 scope named explicitly by the ruling: "Batch P Capability Assessment." Objectives (verbatim): "- assess realised capability / - reassess the chain question / - evaluate PC1–PC7 posture / - validate provider-backed cluster capability claims / - consume the HITL-3 reference corpus as supporting evidence." P5 may evaluate P1–P4 outcomes and P4.5 corpus evidence. **P5 shall not perform reconciliation, ratification, or closure** — "Those remain later lifecycle stages." Execution bounded by the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; "No authority beyond P5 is granted by this ruling." |
| Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) | **Unchanged — still open.** Neither is addressed by P-R9; no P-S4–P-S8 IDs are minted. |

Posture notes:

- P-R9's governing set for the P5 act: the ruling's own bounds (no reconciliation/ratification/closure; no authority beyond P5), the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; the act's record cites its own authority confirmation at execution.
- P-R9 modifies no standing pause: "no ADR-RX-01 implementation" remains in force (not lifted); protected-area rules (interview item 12) are unaffected; O-R10 consensus-before-arbitration remains binding (no arbitration work is contemplated by P5).
- P5 exit evidence per charter §8 row P5: `BATCH_P_CAPABILITY_ASSESSMENT.md` (C8 pattern, §12-style claim triage) — the Batch-O O8 precedent (`conversation_history/HITL-3/Batch-O/BATCH_O_CAPABILITY_ASSESSMENT.md`), consuming the P1–P4 outcomes, the P4.5 corpus evidence, and the recorded evidence corpus.
- Registry propagation: P-R9 row + note added to `DECOR.md`; charter-level disposition recorded at `CHARTER_EVALUATION.md` §21.

**Next step (authority-gated):** P5 execution under P-R9's governing set; the P5 execution record is captured in §12.2 with the assessment artefact at `BATCH_P_CAPABILITY_ASSESSMENT.md`.

---

### 12.2 P5 execution record — Batch P capability assessment (2026-10-13)

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture and PC5):

- **P-R9** — P5 commencement authorised; P5 scope "Batch P Capability Assessment"; objectives verbatim: "- assess realised capability / - reassess the chain question / - evaluate PC1–PC7 posture / - validate provider-backed cluster capability claims / - consume the HITL-3 reference corpus as supporting evidence"; P5 may evaluate P1–P4 outcomes and P4.5 corpus evidence; **P5 shall not perform reconciliation, ratification, or closure** — "Those remain later lifecycle stages"; governing set: the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; "No authority beyond P5 is granted by this ruling." (verbatim §12.1; DECOR.md P-R9 row L23).
- Charter §6.5/§11.5 locator (charter §8 row P5 exit evidence: `BATCH_P_CAPABILITY_ASSESSMENT.md` — C8 pattern, §12-style claim triage); `CHARTER_EVALUATION.md` §8 row P5; §9 PC5. The §21 commencement disposition records the P-R9 ruling's mapping.
- Standing pauses/postures untouched: "no ADR-RX-01 implementation" in force (not lifted); protected-area rules per interview item 12 (`docs/` untouched); O-R10 untouched (no arbitration work); xm8 residual under the P-S3 posture with the P-R5 scheduling discipline (no re-freeze during P3/P4).

**Assessment artefact:** `BATCH_P_CAPABILITY_ASSESSMENT.md` — the C8-pattern assessment (Batch-O O8 precedent, `conversation_history/HITL-3/Batch-O/BATCH_O_CAPABILITY_ASSESSMENT.md`), structured: header + evidence-capture posture + required inputs + question map (P-R9's five objectives mapped to sections); §1 executive summary; §2 before/after per capability (ten rows, before = the Batch-O assessment baseline); §3 strategic/capability objective (the DECOR.md L41 mandate assessed verb-by-verb); §4 PC1–PC7 evidence-status table (dispositions nothing); §5 the chain question re-answered for the new surface (eight-stage walkthrough; the operator-invocation boundary stated); §6 provider-backed cluster capability claim validation (eight claims validated + claim boundaries); §7 the HITL-3 reference corpus consumed as supporting evidence; §8 claim triage (truth scale, §12-style: eleven Reasonable, five Premature, six False); §9 incomplete objectives and remaining work (nine items); §10 closure-readiness input. Key findings: the mandate advanced to LLM-executing, evidence-reachable, and deployment-reachable within recorded boundaries; PC1–PC4 evidenced (accepted as recorded), PC5 this record, PC6 execution-side honoured with reconciliation-side acts pending by design, PC7 not yet due; the deterministic path preserved byte-identically without transport; provider transport optional and host-wired (D2) — the installed evidence run exercised the transport-absent deterministic path, so operator-facing provider invocation from the installed CLI is NOT evidenced and is triaged Premature; the live crossing validates the recorded target (remote Ollama `gemma4:12b`, AC-1), not arbitrary providers (DP-7).

**Evidence re-verification captures** (P5 posture — the Batch-O O8 precedent ran no tests; P-R9 authorises P5 execution, and the evidence re-verification is recorded here):

1. `tests/results/HITL-3/Batch-P/p5-corpus-pytest.txt` — the corpus suite re-verified: **5 passed, 25 subtests passed** in 0.41s (`tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py`); matches the accepted P4.5 posture exactly.
2. `tests/results/HITL-3/Batch-P/p5-cluster-regression-pytest.txt` — the recorded P4/P4.5 regression slice re-captured on the EXACT recorded file lineage: **133 collected, 132 passed, 1 skipped** in 35.30s — the ten files `tests/test_hitl_3_batch_o_o1_cluster_executor.py` (22) + `o2_cluster_identity_determinism` (14) + `o3_cluster_consensus_surface` (16) + `o4_cluster_entry_wiring` (11) + `test_hitl_3_batch_p_p1_unfencing_act.py` (7) + `p2_provider_cluster_path.py` (10, incl. the live-gated skip) + `p3_cli_trace_persistence.py` (19) + `p4_packaging_reachability.py` (6) + `tests/integration/test_hitl_3_batch_m_s2_natos_integration.py` (20) + `tests/integration/test_hitl_3_batch_m_s7_cli_mode_b_integration.py` (8); composition diff-verified against `p4-5-cluster-regression-pytest.txt`. The skip is the P2 live gate — skipped stays skipped (PR4 discipline; the recorded Ollama endpoint remains unavailable per the operator's standing notification).
3. `tests/results/HITL-3/Batch-P/p5-xm8-residual-posture-pytest.txt` — the residual posture observation: **6 failed, 3 passed, 403 subtests passed** in 3.77s; byte-identical to `p4-xm8-residual-posture-pytest.txt` except the runtime figure (3.68s → 3.77s), verified by direct diff — mismatch membership UNCHANGED: `chorais/governance_metadata_family.py`, `chorais/runtime/chorus_executor.py`, `chorais/runtime/persona_executor.py`, and the three chord generated parser files (the pre-existing entry-baseline R1 set).

**First-capture correction event (recorded, never silent):** the first P5 regression capture used an INCORRECT file list — 150 collected (149 passed, 1 skipped): the Batch-M M5S2 request-assembly suite (`tests/test_hitl_3_batch_m_m5s2_request_assembly.py`, 26 tests) in place of the recorded M-S2 NATOS integration suite (`tests/integration/test_hitl_3_batch_m_s2_natos_integration.py`, 20 tests), plus the M-S7 dark suite (`tests/dark/test_hitl_3_batch_m_s7_cli_mode_b_dark.py`, 11 tests), which is not part of the recorded P4/P4.5 slice. The mismatch was identified by comparing the captured composition against the recorded P4/P4.5 evidence artefacts; the capture was REPLACED by the corrected-lineage capture above — nothing is recorded as passed without execution on the recorded lineage. (Precedent: the P4 evidence-recapture event, §10.2.)

**Slice-composition observation (recorded, never silent):** the §10.2 prose describes the P4 regression slice as "O1 + O2 + O3 + O4 + P1 + P2 + P3 + P4 + M5S2 + M-S7 integration + M-S7 dark", but BOTH P4-era captured artefacts (`p4-cluster-regression-pytest.txt`; `p4-5-cluster-regression-pytest.txt`) contain exactly the ten files listed in capture 2 above (133 items — NO dark-suite file, NO M5S2 assembly file). The captured artefacts are authoritative (133 collected / 132 passed / 1 skipped as recorded); the prose label was carried forward from the P3 slice (which DID contain the M5S2 assembly and M-S7 dark files — 125 items: 124 passed, 1 skipped, `p3-cluster-regression-pytest.txt`) and does not match the P4-era artefacts. This observation is left for the tech lead / reconciliation; no evidence value changes and no authority is created by this note.

**The assessment dispositions nothing:** formal PC1–PC7 dispositions remain reconciliation acts (P-R9: "Those remain later lifecycle stages").

**not_touched:**

- Code, tests, fixtures, configuration — no source file, test file, fixture, or configuration file touched (`pyproject.toml`, the engine, the CLI bridge and commands, `chorais/runtime/`, the grammar and parser surfaces, all fixtures — unchanged; P5 is a read-only assessment plus evidence capture).
- `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/` — the grammar surface: unchanged (the corpus exercises the parser read-only).
- `cognition/governance/arbiter.py`, `cognition/cluster/model.py` — the P-R2 docstring files were not touched; no first contact arose in P5.
- CLI Mode B — no CLI Mode B work performed (D2); no ECOS-routed work absorbed (D2).
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (no ADR activity authorised; the standing pause remains in force; the interview item 6 design-documentation permission was not needed — the assessment lives in `conversation_history/HITL-3/Batch-P/` as a programme record).
- xm8 lockdown manifest — untouched (P-S3 posture: OPEN/TRACKED/OWNED/VISIBLE; owning-authority identity UNKNOWN, never silently resolved; P-R5: no re-freeze during P3/P4 — the review/correction/re-freeze activity is the late-stage provenance activity immediately prior to reconciliation).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).
- The P5 writes are limited to: the three `p5-*` evidence artefacts; `BATCH_P_CAPABILITY_ASSESSMENT.md`; this §12.2 record; the session-log status line; `CHARTER_EVALUATION.md` §22.

**Residuals:**

- xm8 interaction (recorded, not reconciled): P5 touched none of the manifest-frozen files. Post-P5 observation (capture 3): the manifest-mismatch subfailure set is UNCHANGED in membership from the P1/P2/P3/P4/P4.5 observations — verified byte-identical to the P4 capture except the runtime figure. The residual remains under the P-S3 posture — surfaced, highlighted, attributable to the manifest-owning authority, and visible in validation outputs — never silently corrected, silently ignored, or silently removed; per P-R5 the manifest is NOT re-frozen during P3/P4 (held) and its review/correction/re-freeze is the late-stage provenance activity immediately prior to reconciliation.
- Full-suite residuals R1–R3 — unchanged (xm8 as above; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure; destinations per Decision 2 / the Batch P reconciliation inventory).

**P5 status:** execution complete — the C8-pattern capability assessment is produced (`BATCH_P_CAPABILITY_ASSESSMENT.md`) with the evidence re-verification captures on the recorded lineage; §9 PC5's closure target is evidenced (the updated truth-scale assessment re-answers the chain question for the new surface). The assessment dispositions nothing: formal PC1–PC7 dispositions remain reconciliation acts. Acceptance of the P5 record remains a tech-lead decision per normal governance control (P-R9: "No authority beyond P5 is granted by this ruling"; Batch-O O-R12 precedent). Next in the recorded expected sequence: the P6 legacy governance-field census (SHOULD — scheduled after P5 per `CHARTER_EVALUATION.md` §8; awaits direction per normal governance control) and the late-stage xm8 Manifest Review and Provenance Freeze immediately prior to reconciliation; reconciliation, ratification, and closure remain later lifecycle stages — this session does not self-commence any of them.

Registry propagation: the P5 execution disposition is recorded at `CHARTER_EVALUATION.md` §22; no DECOR row is created (P5 is an execution act under P-R9, not a new ruling); the session-log status line is updated (P5 executed; assessment produced).

---

## 13. Work Session 5 — P5 Acceptance, P6 Commencement and Execution, and P7 Preparation (2026-10-13)

### 13.1 P-R10 — Work Session 5 authority (verbatim capture)

Received 2026-10-13; authority: figurativelycthulhu, Tech Lead. **The received text carried NO signature block** (recorded at capture; no signature line is invented — P-R8 precedent). Executor-assigned ruling ID: **P-R10** (label: "Work Session 5 authority (P5 acceptance; P6 commencement; P7 preparation direction; reconciliation gate)").

Verbatim (as received; line breaks preserved):

```text
P5 accepted.

Authorise P6.

Prepare P7 (HITL-3 Provenance Freeze)
as the final execution activity before
reconciliation.

Do not commence reconciliation until
P6 and P7 are complete.
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P5 acceptance | **RESOLVED by P-R10** — "P5 accepted." The P5 execution record (§12.2) and the capability assessment (`BATCH_P_CAPABILITY_ASSESSMENT.md`) are accepted as recorded: the evidence re-verification captures on the recorded lineage (corpus suite; the exact 133-item ten-file regression slice after the recorded first-capture correction; xm8 residual posture byte-identical to P4, membership diff-verified unchanged) and the C8-pattern assessment (PC1–PC4 evidenced, PC5 the record itself, PC6 execution-side honoured / reconciliation-side pending by design, PC7 not yet due; claim triage eleven Reasonable / five Premature / six False). The assessment dispositions nothing — formal PC1–PC7 dispositions remain reconciliation acts. The §22 slice-composition observation (§19/§10.2-era prose label vs the captured artefacts) remains recorded for the tech lead / reconciliation — untouched by P-R10. |
| P6 commencement | **AUTHORISED** — "Authorise P6." Activation-sequence step 6 (charter §8) is active. P6 = Legacy Governance-Field Census (SHOULD; absorbed per A3.5/P-S3); charter authority "none new" (charter §6 census row); execution bounded by the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline. Exit evidence per charter §8 row P6: the census record. |
| P7 preparation direction | **DIRECTED — prepare only** — "Prepare P7 (HITL-3 Provenance Freeze) as the final execution activity before reconciliation." Preparation is NOT commencement: the freeze activity itself (manifest review, correction, re-freeze) awaits a separate recorded commencement authority; the xm8 lockdown manifest is NOT touched during preparation. |
| P7 naming | **Recorded explicitly, never silently equated** — P-R5 scheduled the "xm8 Manifest Review and Provenance Freeze" (xm8-termed) as the late-stage Batch P provenance activity immediately prior to reconciliation; P-R10 names P7 "HITL-3 Provenance Freeze". P7 as named appears to designate the P-R5-scheduled activity under a broader (HITL-3-wide) name; the equivalence is a tech-lead/reconciliation determination. Preparation is bounded to the P-R5-scheduled activity's scope plus the provenance-freeze framing the name implies; any additional HITL-3 provenance scope beyond the xm8 manifest would require its own recorded direction (recorded at `P7_PROVENANCE_FREEZE_PREPARATION.md` §2). |
| Reconciliation gate | **ORDERING GATE, not blanket authorisation** — "Do not commence reconciliation until P6 and P7 are complete." establishes sequencing only; it neither commences nor authorises reconciliation. Reconciliation remains a later lifecycle stage awaiting its own recorded authority. |
| Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) | **Unchanged — still open.** Neither is addressed by P-R10; no P-S4–P-S8 IDs are minted. |

Posture notes:

- P-R10's governing set for the P6 act: the ruling's own bounds, the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline; the act's record cites its own authority confirmation at execution (DECOR.md L72 posture).
- P-R10 modifies no standing pause: "no ADR-RX-01 implementation" remains in force (not lifted); protected-area rules (interview item 12) are unaffected; O-R10 consensus-before-arbitration remains binding (no arbitration work is contemplated); P-S1/P-S2 expiry with Batch P closure is unchanged.
- xm8 residual posture unchanged: OPEN / TRACKED / OWNED / VISIBLE; the P-R5 scheduling discipline stands — the manifest is NOT re-frozen during P6 or the P7 preparation, and the review/correction/re-freeze is the late-stage provenance activity (P7) awaiting its own commencement authority. Owner identity remains UNKNOWN — never silently resolved.
- Registry propagation: P-R10 row + note added to `DECOR.md`; charter-level dispositions recorded at `CHARTER_EVALUATION.md` §23 (ruling), §24 (P6 execution), §25 (P7 preparation).

**First-capture correction event (recorded, never silent):** a stray duplicated registry-propagation line (the §9.2-era P-R6 line, "Registry propagation: P-R6 row added to `DECOR.md` … (P3 executed).") was found appended after the §12.2 closing line at the end of this file — an editing artefact duplicating the authoritative line at §9.2. Removed at §13 capture; the authoritative line remains in §9.2. No evidence value changes and no authority is created by this correction.

**Next steps (authority-bounded):** P6 execution under P-R10's governing set (§13.2); P7 preparation only (§13.3 — no freeze execution, manifest untouched); reconciliation NOT commenced (P-R10 gate: awaits P6 + P7 completion and its own recorded authority).

### 13.2 P6 execution record — Legacy Governance-Field Census (2026-10-13)

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture):

- **P-R10** — "Authorise P6."; P6 = Legacy Governance-Field Census (SHOULD; absorbed per A3.5/P-S3); charter authority "none new" (charter §6 census row; §7 row 9 ADOPT (SHOULD); §8 row P6 — exit evidence: census record); governing set: the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline (verbatim §13.1; DECOR.md P-R10 row).
- Charter locators: `CHARTER_EVALUATION.md` §6 census row, §7 row 9, §8 row P6, §8 activation step 6; the §23 commencement disposition records the P-R10 ruling's mapping.
- Standing pauses/postures untouched: "no ADR-RX-01 implementation" in force (not lifted); protected-area rules per interview item 12 (`docs/` untouched); O-R10 untouched (no arbitration work); xm8 residual under the P-S3 posture with the P-R5 scheduling discipline (no re-freeze during P6 or the P7 preparation).

**Census artefacts:**

1. `P6_GOVERNANCE_FIELD_CENSUS.md` — the census record (lineage; authoritative definition; method + limits; per-site classification; enforcement lattice; verdict; not_touched; residuals).
2. `tests/results/HITL-3/Batch-P/p6-governance-field-census-scan.txt` — the raw scan capture (scans A–G: per-name repo-wide counts; the five-name full listing; the production quoted-literal scan; strict per-file counts; the enforcement-point map; the behavioural-corroboration check; directory-level classification).

**Lineage resolved:** the census resolves the recorded UNKNOWN carried from Batch N (`conversation_history/HITL-3/Batch-N/work-units/N2-work-unit.md` §7 L215 — "Whether any production surface still emits legacy governance fields — not established; outside N2 scope"; §9 R3) through the Batch-O deferral (`conversation_history/HITL-3/Batch-O/state/active-tranche.md` L103–107 — "Legacy governance-field census: DEFERRED to charter evaluation.") into Batch P SHOULD scope (A3.5; DECOR.md routed row L79; charter §7 row 9). Never silently resolved; here resolved by census evidence.

**Method (read-only):** exact-token repo-wide scan of the seven authoritative legacy names (`LEGACY_GOVERNANCE_FIELDS`, `chorais/governance_metadata_family.py` L16–26 — no definition invented); quoted-literal subset scan over production trees (candidate payload-key emissions); per-site inspection and classification of every production hit; enforcement-point mapping (all `ensure_canonical_governance_metadata` / `find_legacy_governance_fields` call sites plus layer-level deprecation detectors); behavioural corroboration against the recorded Batch P evidence corpus; directory-level classification of non-production trees. Method limits recorded (static, name-based; dynamic key construction not fully excludable statically — the authoritative mitigation is the runtime ban itself plus the recorded-run corroboration).

**Findings (recorded in full in the census record):**

1. **No production emission of the legacy family.** Five of the seven names (`governanceMetadataShadow`, `governanceProfile`, `governance_tranche`, `governanceTranche`, `governanceEnvelope`) have ZERO production emission sites anywhere — presence limited to the ban definition, one detection tuple (`governanceEnvelope`, `chorais/scena/execution_envelope.py` L1699), one archived pre-X.144 log snapshot (`governance_tranche`, `archive/pre_x144/non_slow_durations.txt` — historic pre-ban emission evidence, archived), and the `build/` mirror.
2. The remaining two names (`governance_metadata`, `governance_profile`) appear in production exclusively as (a) exact-name collisions with distinct, documented schemas that never enter the governance-metadata gates as governance-metadata payloads — the DelegationRequest transport field name; the runtime-loop-v2 sealed-envelope key (`runtime-loop-v2-governance-provenance:1.0.0` schema); the NATOS output-envelope fragment kind; the core-hash identity payload field; the C.6 chorus governance-profile config key; registry enum/alias/coverage/suite names; internal hub attributes carrying canonical payloads; Python identifiers/attributes/TypedDict fields carrying canonical structures — or (b) the ban's own detection/refusal/normalisation machinery.
3. **Enforcement lattice present and loud:** ten production canonical-gate sites (`runtime/canonicalization.py`; `runtime/output_conformance.py`; `runtime/context.py`; `scena/execution_envelope.py`; `execution/runtime_evaluator_invocation.py`; `execution/discovery.py`; `execution/hub.py` X88C1; `chord/bootstrap/run_chord.py`; `chord/ir/effective_builder.py`; the `governance_metadata_bridge.py` canonical-only projection) plus four layer-level deprecation/refusal detectors (`runtime/context_builder.py`; `runtime/assembly_executor.py`; `execution/orchestrator/runtime.py`; `run_chord.py`).
4. **Recorded observations (non-emission, for the owning authority — no change made, the census is read-only):** (i) `runtime_evaluator_invocation.py` L1496's `governance_profile` fallback is unreachable dead code — the L1485 legacy scan (which includes that name) raises first; the `profile_id` fallback remains live; (ii) `chorais/registry/base_registry.py` `_normalize_metadata_extensions` performs registration-time legacy side-channel aliasing (`governance_metadata` → `governance_contract`, canonical-absent-only), coexisting with the hub's invocation-time refusal (X88C1, "does not auto-convert aliases") — a two-layer posture recorded; (iii) the scena/REI layers additionally detect `governanceProfileEnvelope`, a name NOT in the authoritative frozenset — detection only, no ban-definition change made.
5. **Behavioural corroboration:** zero legacy/deprecated-governance refusal lines across every recorded Batch P evidence capture (`tests/results/HITL-3/Batch-P/`, P1–P5) — if any production path fed legacy fields to the loud gates, the recorded governed executions would have failed visibly. They did not.

**Verdict:** the census question is answered **NO** — repo-wide, no production surface emits legacy governance-metadata-family fields onto any payload that reaches the canonical-only gates. N2 §9 R3's risk premise is confirmed on its enforcement half and answered on its emission half. **The census dispositions nothing:** the formal disposition of N2 §9 R3 and of the census SHOULD row remains a Batch P reconciliation act; charter §7 row 9's alternative ("an explicit reconciliation disposition if not executed") does not arise — the census WAS executed, and this record is the exit evidence.

**not_touched:**

- Code, tests, fixtures, configuration — no source file, test file, fixture, or configuration file touched (read-only census; the §4.4 observations and the `governanceProfileEnvelope` detection-superset note are recorded, not "fixed" — no behavioural change is authorised by the census and none was made).
- `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/` — untouched.
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched (no design documentation was needed; the census record lives in `conversation_history/HITL-3/Batch-P/` as a programme record; "no ADR-RX-01 implementation" remains in force).
- xm8 lockdown manifest — untouched (P-S3 posture; P-R5: no re-freeze during P6 or the P7 preparation; the review/correction/re-freeze is the P7 late-stage activity awaiting its own commencement authority).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).
- The P6 writes are limited to: `P6_GOVERNANCE_FIELD_CENSUS.md`; `tests/results/HITL-3/Batch-P/p6-governance-field-census-scan.txt`; this §13.2 record; `CHARTER_EVALUATION.md` §24; the session-log status line.

**Residuals:**

- xm8 residual — unchanged by P6 (OPEN / TRACKED / OWNED / VISIBLE; no P6 activity touched any manifest-frozen file; the census is independent of the manifest posture).
- Full-suite residuals R1–R3 — unchanged (xm8 as above; Batch-M M5S4A timeouts ×2; `tests/verification/test_fastlane_cli.py` intermittent failure; destinations per Decision 2 / the Batch P reconciliation inventory).
- Census observations (§13.2 items 4i–4iii) are recorded findings, not open work units; their disposition (if any) is a reconciliation/tech-lead matter.
- Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) remain open — untouched by P6.

**P6 status:** execution complete — the census record is produced with the raw scan capture; the recorded UNKNOWN is resolved by census evidence; the record dispositions nothing. Acceptance of the P6 record remains a tech-lead decision per normal governance control (P-R10 grants authority for the act, not acceptance of its record; Batch-O O-R12 precedent).

### 13.3 P7 preparation record — HITL-3 Provenance Freeze (2026-10-13)

**Authority:** P-R10's preparation direction — "Prepare P7 (HITL-3 Provenance Freeze) as the final execution activity before reconciliation." — read with P-R5's xm8 Scheduling Decision (the manifest review, correction, and re-freeze scheduled as the late-stage Batch P provenance activity immediately prior to reconciliation; not to be re-frozen during P3 or P4). **Preparation is NOT commencement:** the freeze does not execute on "Prepare"; the xm8 lockdown manifest is NOT touched.

**Preparation artefact:** `P7_PROVENANCE_FREEZE_PREPARATION.md` — purpose (per the recorded P-R5 scheduling: capture the final accepted HITL-3 capability state; avoid repeated manifest churn; support closure provenance and deterministic hash evidence); the naming relationship to the P-R5-scheduled "xm8 Manifest Review and Provenance Freeze" recorded explicitly (P7 as named appears to designate the P-R5-scheduled activity under a broader HITL-3-wide name; the equivalence is a tech-lead/reconciliation determination — never silently equated; preparation bounded to the P-R5 scope plus the provenance-freeze framing); the object of the freeze verified read-only (`tests/fixtures/mvp/lockdown_manifest.json` — the `files` → sha256 lockdown map — pinned by `tests/mvp/test_xm8_lockdown.py`; residual state at preparation: the stable P1–P5 mismatch set, membership-identical across all posture captures); the prepared scope of the freeze execution (review → correction → re-freeze → validation → provenance record, each step loud and attributed); the bounds carried into execution (never silent; owner identity UNKNOWN resolved by or within the commencement ruling — never by executor inference; P-S1/P-S2 expiry unaffected; "no ADR-RX-01 implementation" in force; protected-area rules; O-R10 binds); preconditions table (commencement authority = the open gate; owner identity = unresolved); exit-evidence specification.

**not_touched:** `tests/fixtures/mvp/lockdown_manifest.json` and all code, tests, fixtures, configuration, docs, grammar surfaces — the preparation writes only `P7_PROVENANCE_FREEZE_PREPARATION.md`, this §13.3 record, `CHARTER_EVALUATION.md` §25, and the session-log status line. No git commits.

**P7 status:** PREPARED — NOT COMMENCED. The freeze execution awaits a separate recorded tech-lead commencement authority; the manifest-owning authority identity remains UNKNOWN (never silently resolved). Per P-R10, reconciliation shall not commence until P6 and P7 are complete — this is an ordering gate, not a reconciliation authorisation; reconciliation, ratification, and closure remain later lifecycle stages and this session does not self-commence any of them.

---

## 14. Work Session 7 — P6 Acceptance and P7 Commencement (2026-10-13)

### 14.1 P-R11 — Work Session 7 authority (verbatim capture)

Received 2026-10-13; authority: figurativelycthulhu, Tech Lead. **The received text carried a signature block** ("Signed: figurativelycthulhu / Tech Lead" — recorded at capture; contrast P-R8/P-R10, which were received unsigned). Executor-assigned ruling ID: **P-R11** (label: "Batch P Work Session 7 Authority").

**Numbering observation (recorded, never silent):** the ruling self-labels "Work Session 7"; this session log records no Work Session 6 — P6 execution and P7 preparation (§13.2/§13.3) were executed under P-R10's Work Session 5 authority. The self-label is captured as received and is never silently renumbered; the executor-assigned ruling ID remains P-R11 (renumberable by the tech lead per the DECOR.md note). No Work Session 6 record is invented.

Verbatim (as received; line breaks preserved):

```text
Batch P Work Session 7 Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The P6 execution record is accepted.

The evidence resolves the Batch N
legacy-governance-field uncertainty by
direct repository-wide census.

No dispositions are created by this
ruling.

The census record is accepted as an
input to reconciliation.

Disposition:

P6 COMPLETE

---

P7 Commencement Authority

P7 is authorised to commence.

Formal Name:

HITL-3 Provenance Freeze

Purpose:

Establish the final authoritative
artefact state representing completed
HITL-3 capability.

P7 is not limited to xm8.

xm8 remains the primary provenance
control surface but shall be treated
as one component of the freeze.

---

Manifest Ownership Decision

For the purpose of P7 execution,
the manifest-owning authority is
deemed to be the Batch P Tech Lead
acting under existing tranche
authority.

This disposition applies only for
P7 execution and does not establish
a standing governance role beyond
the freeze activity.

The previously unknown owner is
therefore resolved for P7.

---

Authorised Activities

P7 may:

- review lockdown-manifest contents
- review recorded residuals
- re-freeze hashes
- update xm8 lockdown test comparative hashes
- update provenance records
- verify deterministic artefact state
- validate final manifest membership
- produce freeze evidence
- produce reconciliation inputs

P7 may not:

- introduce new capability
- expand Batch P scope
- alter charter objectives
- perform reconciliation
- perform ratification
- perform closure

---

Required Outputs

P7 shall produce:

1.
Final manifest definition

2.
Final hash set

3.
Residual disposition inventory

4.
Provenance freeze evidence

5.
Recommendation:

GREEN

or

RATIFIED DRIFT REQUIRED

for reconciliation consideration

P7 creates recommendations only.

Final disposition remains a
reconciliation authority act.

---

Expected Sequence

P7
HITL-3 Provenance Freeze

↓

Reconciliation

↓

Ratification

↓

Closure

↓

ECOS readiness determination

Execution remains bounded by:

- Batch P charter
- DECOR-X.9.1
- P-R10 ordering
- existing authority grants
- standing constraints

No authority beyond P7 is granted by
this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P6 acceptance | **RESOLVED by P-R11** — "The P6 execution record is accepted." The evidence "resolves the Batch N legacy-governance-field uncertainty by direct repository-wide census"; "No dispositions are created by this ruling"; "The census record is accepted as an input to reconciliation." Disposition: **P6 COMPLETE**. The census record (§13.2; `P6_GOVERNANCE_FIELD_CENSUS.md`) is the charter §8 row P6 exit evidence and is now an accepted reconciliation input — the census's own dispositions-nothing posture is unchanged (formal N2 §9 R3 and census-row dispositions remain reconciliation acts). |
| P7 commencement | **AUTHORISED** — "P7 is authorised to commence." Formal name: HITL-3 Provenance Freeze. Purpose (verbatim): "Establish the final authoritative artefact state representing completed HITL-3 capability." The naming question recorded at `P7_PROVENANCE_FREEZE_PREPARATION.md` §2 is **resolved by the ruling's own text**: "P7 is not limited to xm8. xm8 remains the primary provenance control surface but shall be treated as one component of the freeze." — the P-R5-scheduled "xm8 Manifest Review and Provenance Freeze" is the xm8 component of the broader P7 freeze; the determination is now the ruling's own, recorded explicitly and no longer left as an executor-observed equivalence. |
| Manifest ownership | **RESOLVED FOR P7 ONLY** — "the manifest-owning authority is deemed to be the Batch P Tech Lead acting under existing tranche authority. This disposition applies only for P7 execution and does not establish a standing governance role beyond the freeze activity. The previously unknown owner is therefore resolved for P7." The opening posture (owner identity UNKNOWN — never silently resolved; DECOR.md routed row L82, inherited constraint L98) is superseded for P7 execution by the ruling's own explicit scoping — recorded here, not silently amended; the routed-table and inherited-constraint records stand as opening records. |
| Authorised activities | **Verbatim bounds** — P7 may: review lockdown-manifest contents; review recorded residuals; re-freeze hashes; update xm8 lockdown test comparative hashes; update provenance records; verify deterministic artefact state; validate final manifest membership; produce freeze evidence; produce reconciliation inputs. |
| Prohibited | **Verbatim bounds** — P7 may not: introduce new capability; expand Batch P scope; alter charter objectives; perform reconciliation; perform ratification; perform closure. |
| Required outputs | **Five, verbatim** — 1. Final manifest definition; 2. Final hash set; 3. Residual disposition inventory; 4. Provenance freeze evidence; 5. Recommendation (GREEN or RATIFIED DRIFT REQUIRED) for reconciliation consideration. "P7 creates recommendations only. Final disposition remains a reconciliation authority act." — the recommendation is evidence for reconciliation, not a disposition. |
| Expected sequence | **Tail EXTENDED** — P7 → Reconciliation → Ratification → Closure → **ECOS readiness determination**. The P-R5 recorded sequence (P3 → P4 → P5 → xm8 Manifest Review and Provenance Freeze → Reconciliation → Ratification → Closure) is carried and extended by the final element; the extension is propagated to the records (DECOR.md P-R11 row/note; charter §26). ECOS readiness determination is a post-closure consideration, not Batch P work. |
| Governing set | **Verbatim** — execution "bounded by: Batch P charter; DECOR-X.9.1; P-R10 ordering; existing authority grants; standing constraints"; "No authority beyond P7 is granted by this ruling." P-R10's ordering gate remains binding as a named bound. |
| Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) | **Unchanged — still open.** Neither is addressed by P-R11; no P-S4–P-S8 IDs are minted. |

Posture notes:

- P-R11 is the commencement authority the P7 preparation (§13.3) awaited: both §25 preconditions that were NOT MET — separate recorded commencement authority, and owner identity resolved within the commencement ruling — are now MET by the ruling's own text. The freeze executes under the ruling's bounds; the manifest is no longer under the no-re-freeze discipline (that discipline applied "during P3 or P4" per P-R5 and the late-stage activity is now commenced by P-R11).
- Charter §5 (Out of Scope, L104) recorded the xm8 lockdown-manifest re-freeze as "not Batch P implementation work" with the owning authority UNKNOWN, "corrected or ratified as recorded drift at Batch P reconciliation." P-R11 explicitly authorises the re-freeze as P7 within Batch P and resolves the owner for P7 only — the supersession is by explicit recorded authority, captured here and at charter §26; §5 is not rewritten (opening record). The Decision 2 posture's alternative branch ("corrected OR ratified as recorded drift") remains open to reconciliation: the freeze is a correction under authority, and ratification of the correction remains a reconciliation act.
- The authorised activity "update xm8 lockdown test comparative hashes" — its concrete mapping is an execution-time finding to be recorded in the freeze record: preliminary read of `tests/mvp/test_xm8_lockdown.py` (read-only) shows the test embeds NO hashes; it pins `version` == `X.M.8`, `status` == `locked`, an exact `locked_surfaces` dict, and compares every manifest `files` entry against live sha256. The comparative hashes therefore live in the manifest itself; the activity maps to manifest re-pin, and no test-file edit is needed or performed (the test file is itself xm8-pinned — `recovery_re_pinned` history).
- xm8 residual posture until freeze completion: OPEN / TRACKED / OWNED / VISIBLE — the freeze is the LOUD recorded correction event P-R5 deferred: before/after evidence is required (before-state manifest digest + full copy; re-pin map with from→to per divergent entry; post-freeze validation), the residual was never silently corrected and must not be now, and the manifest is "updated rather than replaced" (manifest's own `rebaseline` convention).
- Standing pauses untouched: "no ADR-RX-01 implementation" in force (not lifted); protected-area rules (interview item 12) unaffected; O-R10 consensus-before-arbitration remains binding (no arbitration work is contemplated); P-S1/P-S2 expiry with Batch P closure is unchanged.
- The freeze may touch ONLY: `tests/fixtures/mvp/lockdown_manifest.json` (hash values + `rebaseline` provenance entries per the manifest's own schema), provenance records, evidence artefacts under `tests/results/HITL-3/Batch-P/`, the freeze record, and the session records. No code, test, fixture, configuration, docs, or grammar surface is touched; membership is validated, never expanded (membership invention is not authorised); epochs and `locked_surfaces` are unchanged (epoch advancement is a separate authority act none of P1–P11 grants).
- Registry propagation: P-R11 row + note added to `DECOR.md`; charter-level dispositions recorded at `CHARTER_EVALUATION.md` §26 (ruling) and §27 (P7 execution, to follow).

**Next steps (authority-bounded):** P7 execution under P-R11's verbatim bounds (§15 to follow) producing the five required outputs, recommendation only; reconciliation NOT commenced — the P-R10 gate is satisfied for reconciliation to be *considered* only when P6 and P7 are both complete (P6 complete §13.2; P7 executing), and reconciliation still awaits its own recorded authority.

### 15.1 P7 execution record — HITL-3 Provenance Freeze (2026-10-13)

**Authority at execution** (the act's own recorded authority confirmation, per DECOR.md L72 posture):

- **P-R11** — "P7 is authorised to commence." Formal name: HITL-3 Provenance Freeze; purpose: "Establish the final authoritative artefact state representing completed HITL-3 capability"; "P7 is not limited to xm8 — xm8 remains the primary provenance control surface but shall be treated as one component of the freeze"; manifest ownership deemed the Batch P Tech Lead for P7 execution only; nine authorised activities; six prohibitions; five required outputs with "P7 creates recommendations only"; governing set verbatim: "Batch P charter; DECOR-X.9.1; P-R10 ordering; existing authority grants; standing constraints"; "No authority beyond P7 is granted by this ruling." (verbatim §14.1; DECOR.md P-R11 row).
- Charter locators: `CHARTER_EVALUATION.md` §26 (P-R11 disposition), §27 (P7 execution); the §25 preconditions that were NOT MET (commencement authority; owner identity) are MET by the ruling's own text.
- Standing pauses/postures untouched: "no ADR-RX-01 implementation" in force (not lifted); protected-area rules per interview item 12; O-R10 binds; P-S1/P-S2 expiry unchanged.

**Execution artefacts:**

1. `P7_PROVENANCE_FREEZE_RECORD.md` — the freeze record: the five required outputs (final manifest definition; final hash set; residual disposition inventory; provenance freeze evidence; recommendation GREEN — recommendation only).
2. `tests/results/HITL-3/Batch-P/p7-lockdown-manifest-before-freeze.json` / `p7-lockdown-manifest-after-freeze.json` — full before/after manifest copies (digests `80db30e3…735` → `72586f2b…8c6`).
3. `tests/results/HITL-3/Batch-P/p7-repin-map.json` — membership validation (403/403, zero missing), the 6-entry from→to re-pin map, stability flags, attribution observations (git last-commit evidence; no per-entry batch attribution asserted beyond recorded acts).
4. `tests/results/HITL-3/Batch-P/p7-refreeze-script.py` — the exact re-freeze script, preserved per the manifest's own ruled-script-record convention (asserts version/status/locked_surfaces unchanged; validates membership; re-pins divergent entries only; appends `p7_re_pinned`/`p7_freeze_note`; double-hash stability checks).
5. `tests/results/HITL-3/Batch-P/p7-xm8-before-freeze-pytest.txt` / `p7-xm8-post-freeze-pytest.txt` / `p7-cluster-regression-pytest.txt` / `p7-corpus-pytest.txt` — posture and validation captures.

**The freeze act (loud, never silent):** the residual was captured pre-freeze in its recorded posture (`6 failed, 3 passed, 403 subtests passed`; the six SUBFAILED paths exactly the membership-stable P1–P5 mismatch set); the six divergent entries were then re-pinned to the current accepted tree state under P-R11 authority (re-pin map with from→to per entry); a full before/after line diff verified the correction scope is EXACTLY the 6 pinned-hash value pairs plus the appended `rebaseline` provenance keys — zero other changes; the manifest was updated rather than replaced; `rebaseline` was extended in the manifest's own schema/conventions (`p7_re_pinned` + `p7_freeze_note`, following the `m5s3_re_pinned`/`m5s3_note` precedent); epochs and `locked_surfaces` unchanged (no epoch advancement authorised); membership unchanged (validated, never expanded — zero additions, zero prunes).

**Execution findings (recorded):**

1. **"Update xm8 lockdown test comparative hashes" maps to manifest re-pin** — `tests/mvp/test_xm8_lockdown.py` embeds NO hashes: it pins `version == "X.M.8"`, `status == "locked"`, an exact `locked_surfaces` dict, and compares every manifest `files` entry against live sha256 (L68–72). The comparative hashes live in the manifest itself; no test-file edit was needed or performed (the test file is itself xm8-pinned — `rebaseline.recovery_re_pinned` history). The P-R11 activity list is fully discharged by the acts in the freeze record §0 table.
2. **Manifest-ownership resolution honoured as scoped** — the freeze records the owner as the Batch P Tech Lead for P7 execution only, per the ruling's own scope statement; no standing governance role is established, and the opening routed-table/inherited-constraint records stand unamended.
3. **The naming question is resolved by the ruling itself** — `P7_PROVENANCE_FREEZE_PREPARATION.md` §2 recorded the P7 ≡ P-R5-scheduled-activity equivalence as an executor observation; P-R11's "P7 is not limited to xm8" text performs the determination: broader name, xm8 as primary component. Recorded explicitly at §14.1 and in the freeze record.
4. **No additional HITL-3 provenance surface required correction** — the recorded programme artefact state (session records, DECOR, charter, census, assessment, evidence captures) was reviewed under the freeze and found already recorded and internally consistent as captured; the manifest was the single divergent deterministic-provenance surface. Recorded as a P7 finding for reconciliation consideration (freeze record §1).

**not_touched:**

- Code, tests, fixtures, configuration — untouched. `tests/mvp/test_xm8_lockdown.py` NOT edited (no hash embedded to update; the file is itself pinned and remains matching).
- Grammar surfaces — `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/` untouched.
- `docs/architecture/`, `docs/design/`, `docs/adr/` — untouched; "no ADR-RX-01 implementation" in force.
- Membership — zero entries added, removed, or pruned (membership validation ≠ membership invention).
- Epochs/`locked_surfaces`/`version`/`status` — unchanged (asserted by the script and the green test).
- Batch-O and all other tranches' records (protected; cited by path + locator only).
- No git commits (no unsolicited commits).
- The P7 writes are limited to: `tests/fixtures/mvp/lockdown_manifest.json` (6 hash values + `rebaseline` append); the eight evidence artefacts under `tests/results/HITL-3/Batch-P/`; `P7_PROVENANCE_FREEZE_RECORD.md`; this §15 record; `CHARTER_EVALUATION.md` §26/§27; the DECOR P-R11 row + note; the session-log status line.

**Validation (all green, recorded lineage):**

1. xm8 lockdown post-freeze — `tests/mvp/test_xm8_lockdown.py`: **3 passed, 409 subtests passed** (pre-freeze: 6 failed, 3 passed, 403 subtests passed — the recorded residual's final posture, now resolved by the freeze, not by test changes).
2. Regression slice — the exact recorded 133-item ten-file lineage (O1 + O2 + O3 + O4 + P1 + P2 + P3 + P4 + M-S2 NATOS integration + M-S7 CLI Mode B integration): **132 passed, 1 skipped** (the P2 live gate; skipped stays skipped — live provider not invoked, per the recorded PR4 posture; no ollama/backend call was made during P7).
3. Corpus — HITL-3 Chord Reference Corpus suite: **5 passed, 25 subtests passed**.
4. Deterministic artefact state — live-hash snapshots computed twice and equal; manifest digest stable across re-reads; all 403 entries equal to live state post-write.

**Residuals:**

- xm8 residual — resolved by the authorised freeze (P-R11); its ratification remains a Batch P reconciliation act (Decision 2's "corrected OR ratified" branches: the correction branch was exercised under authority; the ratification branch remains the reconciliation act). The residual was never silently corrected, silently ignored, or silently removed — the before/after evidence trail makes the correction loud.
- Full-suite residuals R2/R3 — unchanged (destinations per Decision 2 / the reconciliation inventory; R3 to the verification-suite owning authority).
- Census observations (§13.2 items 4i–4iii) and the §22 slice-composition observation — unchanged, recorded for the owning authority / reconciliation.
- Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) — remain open, untouched by P7.

**P7 status:** execution COMPLETE — the five required outputs are produced in `P7_PROVENANCE_FREEZE_RECORD.md` with recommendation **GREEN** (recommendation only; "Final disposition remains a reconciliation authority act"). The P-R10 ordering gate is satisfied for reconciliation to be *considered* (P6 complete §13.2; P7 complete this section) — reconciliation itself is NOT commenced, NOT authorised, and awaits its own recorded tech-lead ruling; ratification, closure, and the ECOS readiness determination remain later lifecycle stages per the P-R11 expected sequence.

**Next steps (authority-gated):** reconciliation awaits its own recorded tech-lead authority (P-R10 gate satisfied for consideration; P-R11 sequence: Reconciliation → Ratification → Closure → ECOS readiness determination). No further Batch P execution activity is authorised by any live ruling.

---

## 16. Reconciliation Commencement (2026-10-13)

### 16.1 P-R12 — Batch P Reconciliation Authority (verbatim capture)

Received 2026-10-13; authority: figurativelycthulhu, Tech Lead. **The received text carried a signature block** ("Signed: figurativelycthulhu / Tech Lead" — recorded at capture). Executor-assigned ruling ID: **P-R12** (label: "Batch P Reconciliation Authority"). This ruling authorises the reconciliation lifecycle stage (the stage the P-R10/P-R11 ordering gates held open) and dispositions the execution phase as complete.

Verbatim (as received; line breaks preserved):

```text
Batch P Reconciliation Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The P7 execution record is accepted.

The HITL-3 Provenance Freeze recommendation
GREEN is accepted as a reconciliation input.

The Batch P execution phase is complete.

The following execution streams are accepted
as complete:

P1  Unfencing
P2  Provider-Backed Governed Execution
P3  Trace Persistence / Retrieval
P4  Packaging and Installed Reachability
P4.5 HITL-3 Chord Reference Corpus
P5  Capability Assessment
P6  Legacy Governance-Field Census
P7  HITL-3 Provenance Freeze

No further implementation work is authorised
under these workstreams.

Reconciliation Authority

Batch P Reconciliation is authorised
to commence.

Purpose:

- evaluate realised capability
- evaluate charter success criteria
- disposition remaining residuals
- disposition all DECOR items
- disposition all open rulings
- determine ratification readiness
- determine HITL-3 closure readiness

Reconciliation may create findings,
recommendations, and dispositions.

Reconciliation may not:

- introduce new capability
- expand Batch P scope
- introduce new workstreams
- reopen completed execution work
without recorded evidence

The reconciliation record shall identify
and disposition every remaining open item.

Outstanding Item 1
CS5 Conditional Scope

Status:

NOT EXERCISED

No authority grant was requested.

No authority grant was issued.

No implementation was performed.

Required Reconciliation Disposition:

One of:

- Closed Not Exercised

or

- Re-routed with destination and owner

CS5 is not permitted to remain
undispositioned.

Outstanding Item 2
P-S4 through P-S8 Re-adoption

Status:

OPEN

No explicit re-adoption ruling was recorded.

Required Reconciliation Evaluation:

Determine:

- whether the posture was observed
  during Batch P execution

- whether the posture remains required

- whether any successor carriage is
  necessary

Required Reconciliation Disposition:

One of:

- Accepted As Observed
- Accepted With Variance
- Not Required
- Successor Carriage

The evaluation must be explicit.

P-S4 through P-S8 are not permitted to
remain unresolved through closure.

Residual Posture

xm8 lockdown manifest

Status:

RESOLVED THROUGH P7 PROVENANCE FREEZE

Frozen digest:
72586f2b…8c6

Recommendation:
GREEN

No outstanding manifest divergence exists
at reconciliation entry.

Remaining residuals:

R2
Batch M timeout posture

R3
Verification-suite observation(s)

Census observations

Any additional reconciliation findings
surfaced from accepted records

shall be dispositioned explicitly.

Expected Sequence

Reconciliation

↓

Ratification Review

↓

Ratification

↓

Closure

↓

HITL-3 Completion Determination

↓

ECOS Readiness Determination

Execution remains bounded by:

- Batch P charter
- DECOR-X.9.1
- existing authority grants
- standing constraints
- recorded tranche history

No authority beyond reconciliation is
granted by this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| P7 record acceptance | **RESOLVED by P-R12** — "The P7 execution record is accepted." The HITL-3 Provenance Freeze recommendation GREEN "is accepted as a reconciliation input." The P7 freeze record (`P7_PROVENANCE_FREEZE_RECORD.md`; §15.1) is now an accepted reconciliation input; the recommendation's recommendation-only discipline is unchanged (acceptance of the recommendation as input ≠ disposition of the residual — the residual posture is itself ruled below). |
| Execution phase | **COMPLETE — ruled** — "The Batch P execution phase is complete." Eight execution streams accepted as complete by name (P1, P2, P3, P4, P4.5, P5, P6, P7). "No further implementation work is authorised under these workstreams." This is the tech-lead acceptance of the entire execution phase; the acceptance of each stream's record is thereby consolidated (P-R3, P-R5, P-R7, P-R9, P-R10, P-R11, P-R12 chain). |
| Reconciliation commencement | **AUTHORISED** — "Batch P Reconciliation is authorised to commence." Purpose (verbatim, seven objectives): evaluate realised capability; evaluate charter success criteria; disposition remaining residuals; disposition all DECOR items; disposition all open rulings; determine ratification readiness; determine HITL-3 closure readiness. Powers: "Reconciliation may create findings, recommendations, and dispositions." Prohibitions (verbatim): may not introduce new capability; expand Batch P scope; introduce new workstreams; reopen completed execution work without recorded evidence. Completeness demand: "The reconciliation record shall identify and disposition every remaining open item." |
| Outstanding Item 1 — CS5 Conditional Scope | **Disposition directed, choice evidence-determined** — status NOT EXERCISED ("No authority grant was requested. No authority grant was issued. No implementation was performed."). Required reconciliation disposition: one of "Closed Not Exercised" or "Re-routed with destination and owner"; "CS5 is not permitted to remain undispositioned." This resolves standing item 2 (open since opening — charter §6.5/§10 CS5 conditional; DECOR routed row L79 "Still Open"). The ruling records the factual status itself; the disposition is executed at reconciliation on that recorded basis. |
| Outstanding Item 2 — P-S4 through P-S8 Re-adoption | **Evaluation directed; explicit disposition required** — status OPEN ("No explicit re-adoption ruling was recorded."). Required evaluation: whether the posture was observed during Batch P execution; whether the posture remains required; whether any successor carriage is necessary. Required disposition: one of Accepted As Observed / Accepted With Variance / Not Required / Successor Carriage. "The evaluation must be explicit." "P-S4 through P-S8 are not permitted to remain unresolved through closure." This resolves standing item 4 (open since opening — no P-S4–P-S8 IDs ever minted; DECOR notes; charter evaluation standing item). |
| Residual posture | **xm8 RESOLVED THROUGH P7 PROVENANCE FREEZE (ruled)** — frozen digest `72586f2b…8c6` (matches the freeze record's after-digest); recommendation GREEN accepted; "No outstanding manifest divergence exists at reconciliation entry." Remaining residuals ruled into the reconciliation inventory: R2 (Batch M timeout posture), R3 (verification-suite observation(s)), census observations, and "any additional reconciliation findings surfaced from accepted records" — "shall be dispositioned explicitly." |
| Expected sequence | **Tail revised** — Reconciliation → **Ratification Review** → Ratification → Closure → **HITL-3 Completion Determination** → ECOS Readiness Determination. Two new elements relative to the P-R11 tail (Ratification Review; HITL-3 Completion Determination); the P-R5-origin tail is fully superseded by this ruling. Ratification and closure remain authority acts AFTER the review — reconciliation determines readiness, never performs them. |
| Governing set | **Verbatim** — "bounded by: Batch P charter; DECOR-X.9.1; existing authority grants; standing constraints; recorded tranche history"; "No authority beyond reconciliation is granted by this ruling." Note: the P-R10/P-R11 ordering gates are satisfied and no longer appear as bounds; "recorded tranche history" is added as a bound. |
| Standing items 2 and 4 | **RESOLUTION PATH RULED** — both are the Outstanding Items 1 and 2; both resolve at reconciliation by the directed dispositions above. Neither remains open past this reconciliation. |

Posture notes:

- P-R12 is the reconciliation authority the P-R10/P-R11 gates awaited. With it, every gate between execution and the reconciliation record is satisfied: P6 complete (P-R11), P7 complete (P-R11 commencement + P-R12 acceptance), GREEN recommendation accepted as input.
- The ruling's eight-stream acceptance list consolidates the per-stream acceptances already recorded (P1→P-R3; P2→P-R5; P3→P-R7; P4+P4.5→P-R9; P5→P-R10; P6→P-R11; P7→P-R12); the reconciliation report verifies each against its recorded evidence (never re-opening them: "reopen completed execution work without recorded evidence" is prohibited — and each stream HAS recorded evidence).
- Reconciliation operates under the fugue-reconcile discipline (five-state taxonomy, evidence citations, routing table, readiness assessment) specialised by this ruling's directed dispositions; reconciliation creates no capability, no scope, no workstreams, and never ratifies or closes.
- Standing pauses untouched by the ruling itself: "no ADR-RX-01 implementation" remains in force (the reconciliation records it as PAUSED-evidenced with its citations — it is never treated as lifted); protected-area rules; O-R10 binds; P-S1/P-S2 expire with Batch P closure per their own terms (recorded in the report; expiry is a closure event, not a reconciliation act).
- Registry propagation: P-R12 row + note added to `DECOR.md`; charter-level dispositions recorded at `CHARTER_EVALUATION.md` §28 (ruling) and §29 (reconciliation execution, to follow); the reconciliation report is created at `conversation_history/HITL-3/Batch-P/reconciliation-report.md` (fugue-reconcile Phase 6 path).

**Next steps (authority-bounded):** reconciliation execution under P-R12 + fugue-reconcile (§17 to follow): readiness check → declared-work inventory → recorded-output inventory → dispositions → Outstanding Items 1 and 2 → residual inventory → routing → report → working-state update. Ratification and closure NOT performed — the report determines readiness only (P-R12 expected sequence: Ratification Review is the next stage AFTER reconciliation, awaiting its own recorded authority).

Registry propagation: the P6 execution disposition is recorded at `CHARTER_EVALUATION.md` §24; the P7 preparation disposition at §25; no DECOR rows are created for the execution acts (P6/P7-preparation are execution acts under P-R10, not new rulings); the session-log status line is updated (P5 accepted; P6 executed; P7 prepared).

---

## 17. Tranche Reconciliation (2026-10-13)

### 17.1 Reconciliation record (fugue-reconcile Phase 6)

Reconciliation executed under P-R12 (§16.1) + fugue-reconcile v1.0, bound by Fugue Governance Core v1.0 (compatibility mode not active). Authoritative record: **`conversation_history/HITL-3/Batch-P/reconciliation-report.md`** (this section is the chronology; the report is the evidence). No Phase 5 disposition grants were required — no UNRECORDED, UNDECLARED, or UNKNOWN-destination items exist; the report location was recorded-confirmed by the §16.1 posture note (L1975).

**Readiness: PASS.** Active-tranche marker present (Batch P ACTIVE); no pre-existing report; ordering gates satisfied and consumed (P6 COMPLETE — P-R11; P7 COMPLETE — P-R11 commencement + P-R12 acceptance); all declared work terminal (8/8 streams accepted-complete, consolidated by P-R12's eight-stream acceptance list); evidence artefacts present (33 per-stream result files; 5 corpus fixtures + README; inter-tranche entry baseline; 8 p7-* freeze artefacts); reconciliation-entry verification green — xm8 lockdown suite 3 passed / 409 subtests (`tests/results/HITL-3/Batch-P/recon-xm8-entry-pytest.txt`) and HITL-3 reference corpus 5 passed / 25 subtests (`recon-corpus-entry-pytest.txt`), corroborating the P7 captures, which remain primary. Startup artefacts: recorded-by-design absence (retired at Batch-O closure; the Priority-1 marker governs — Batch N/O precedent).

**Dispositions (report §Disposition Table):** declared items — **17 RECORDED · 1 PARTIAL-RECORDED · 0 UNRECORDED · 0 UNDECLARED · 1 DEFERRED**, plus **1 Closed Not Exercised** (P-R12-directed) and **1 PAUSED-evidenced**. The PARTIAL-RECORDED row is the exit expectations' closure/ratification half — the inherent pre-closure remainder, routed. Directed and residual dispositions (12, all explicit per P-R12's "shall be dispositioned explicitly"):

- **Outstanding Item 1 — CS5 Conditional Scope: CLOSED NOT EXERCISED.** Status ruled NOT EXERCISED by P-R12 itself (no grant requested, issued, or implemented); corroborated by charter §8 conditional-unscheduled, DECOR routed row L82 ("Still Open — not granted by this opening"), and O-R10 never triggered (no arbitration work in any record; adjudication inert). The two underlying authority decisions (consensus/response-contract placement; route-level dissent-sourcing mandate) remain recorded future-authority items with existing destinations (Batch-O reconciliation Routing rows 3–4 — cited, not re-routed). CS5 is not carried as a Batch P remainder.
- **Outstanding Item 2 — P-S4 through P-S8 Re-adoption: ACCEPTED AS OBSERVED.** Explicit evaluation recorded (report §Outstanding Item 2): the only recorded definition of the five disciplines is charter §8 L244 (the IDs were never minted — "No explicit re-adoption ruling was recorded."); all five (residual-aware full-suite discipline; real-wired tests; no unsolicited commits; no speculative implementation beyond approved streams; impasse → pause for authority) were observed throughout execution with no variance, each with cited evidence (entry-baseline-governed residuals; the real live crossing with skipped-stays-skipped discipline; no git operations in any record; per-ruling scope bounds with CS5/Mode-B exclusion; live-gate pause recorded and P7 preparation awaiting commencement authority). Core-substance disciplines remain in force through the Governance Core (charter §8 L243; DECOR note L31); successor carriage via the recorded next-opening charter-evaluation re-adoption mechanism — no new IDs minted by reconciliation (minting is a tech-lead authority act).
- **xm8 lockdown-manifest residual: CLOSED — RESOLVED THROUGH P7 PROVENANCE FREEZE; the freeze event is ratified by this reconciliation record.** P-R12 rules the residual RESOLVED THROUGH P7 (frozen digest `72586f2b…8c6`; "No outstanding manifest divergence exists at reconciliation entry"); the Decision 2 correction branch was exercised under P-R11 authority (owner deemed the Batch P Tech Lead for P7 execution only), loudly, with before/after digests, the 6-entry re-pin map, line-diff-verified correction scope, membership 403/403 validated, and post-freeze validation green; the residual was surfaced at every P1–P5 posture capture and never silently corrected, ignored, or removed.
- **R2 (Batch-M M5S4A timeouts ×2): RATIFIED AS RECORDED DRIFT — owner recorded: Batch-M legacy deferred items** (stable, pre-dating Batch P, outside Batch P scope/blast radius and authority; the entry baseline's own disposition path "correct, or ratify as recorded drift with recorded owner" — ratification branch exercised; remains surfaced).
- **R3 (`tests/verification/test_fastlane_cli.py` intermittent): RATIFIED AS RECORDED DRIFT — routed to the verification-suite owning authority** (destination recorded at opening, DECOR routed row R3; remains surfaced, attributable, visible).
- **R4 (run-1 timeout identities unrecoverable): CLOSED as a recorded instrument limitation** (the baseline itself classifies it "not as residual classes").
- **Census observations (4i–4iii): CLOSED as recorded observations** — the census verdict resolves the Batch-N UNKNOWN (no production emission of legacy governance fields); the census record dispositions nothing and records the observations as "recorded findings, not open work units"; this reconciliation closes them with no scope created and no code change authorised; retained visible in the census record for any future owning-authority consideration.
- **§22 item 4 slice-composition observation: CLOSED as a recorded notational observation** — the captured evidence artefacts are authoritative (both P4-era captures hold exactly the ten-file, 133-item lineage; every acceptance and re-verification relied on the captures); no evidence value changes.
- **P-S2 "charter §6 item 1" citation-vs-locator tension: CLOSED as a recorded notation tension** — the A3.2 verbatim text stands as captured; the substantive authority is unambiguous from the ruling's operative text and its recorded application (P-R4 D1/D2; P-R5 acceptance).
- **P-R2 docstring first-contact grant: RECORDED and unexercised** — no first contact with either file recorded in any P execution record; the stale-docstring drift remains a recorded finding (charter PR7); the grant is Batch-P-bounded and expires with Batch P closure.
- **V-3 procedure termination defect and the entry-baseline grammar-gate re-closure UNKNOWN: remain recorded programme-level open notes**, routed to governance-maintenance visibility (never Batch P work).
- **HITL-3 §3.6 condition 4: SATISFIED on this record via the ratified-drift branch** (xm8 corrected under authority and closed; R2/R3 ratified with recorded owners; R4 closed as instrument limitation). The suite is not green and is not claimed green.

**Routing (report §Routing Table):** 12 rows, all evidence-backed, **0 UNKNOWN** — post-reconciliation authority stages; exit-expectations remainder; CLI Mode B → ECOS entry-debt register (unchanged); R2/R3 recorded owners; V-3; grammar-gate UNKNOWN; P-S1/P-S2 expiry (closure event); the ADR-RX-01 standing pause (in force); census findings; the standing-rule carriage mechanism; ADR-RX-01 row.

**UNDECLARED findings: none.** Every recorded output is declared by its owning stream, by P-R8, by the D4/P-R7 acceptance, or by this reconciliation (entry-verification captures). **Open decisions: none remaining within reconciliation authority** — no grants were needed; the unexercised authority stages are recorded boundaries, not open decisions.

**Phase 7 determinations (report §Closure Readiness Assessment):** tranche evidence complete; findings stable; deferred items routed (12/12). Capability assessment required (mandatory triggers met) and **condition satisfied**: BATCH_P_CAPABILITY_ASSESSMENT.md exists, is accepted (P-R10), and is consumed under Phase 3B — no capability conclusions generated and no new assessment recommendation (the Phase 7 recommendation slot is discharged by the accepted P5 record; Batch-O precedent). **Ratification readiness: determined — evidence prepared, sufficient for the Ratification Review stage to be convened** (PC1–PC5 EVIDENCED; PC6 EVIDENCED with reconciliation-side acts discharged by this record; PC7 EVIDENCED — every DECOR routed item and work item dispositioned). **HITL-3 closure readiness: determined — the Batch P evidence package is complete for the closure decision**; the HITL-3 Completion Determination remains a post-closure authority stage.

**Confidence: 45 (LOW)** — arithmetic: 0 +20 (all declared items RECORDED/resolved with acceptance rulings, Batch-O precedent) +10 (12/12 evidenced destinations) +10 (mutual consistency; the two notational discrepancies resolved as clarifications) +5 (mirrors agree on opening-era content; staging-by-design surfaced); no negative signals. Decoupled from closure readiness.

**Observable risks (9, disclosed):** ratification/closure unexercised; standing pause in force and P-S1/P-S2 expiry at closure; suite not green (ratified-drift branch); operator-facing installed-CLI provider invocation not evidenced (ECOS register); live validation bounded to the recorded target; xm8 forward re-freeze requires authority; reliance on captured artefacts over prose labels; programme-level open notes (V-3, grammar-gate UNKNOWN, stale docstrings with the expiring grant); staging-mirror design.

**Working state (Phase 8):** reconciliation status line appended to `.fugue/state/active-tranche.md` (append-only); staging mirror `.fugue/state/tranche-reconcile-report.md` created (staging only — the programme record is authoritative); `tranche-map.md` untouched (the tranche remains active); startup artefacts untouched. No git operations performed. **Boundary: this reconciliation never closes, certifies, or ratifies.** Ratification Review → Ratification → Closure → HITL-3 Completion Determination → ECOS Readiness Determination remain later authority stages per the P-R12 expected sequence; "no ADR-RX-01 implementation" remains in force; P-S1/P-S2 expire with Batch P closure — post-closure cluster execution/activation and unfencing require separate recorded authority.

---

## 18. Ratification Review Commencement and Execution (2026-10-13)

### 18.1 P-R13 — Batch P Ratification Review Authority (verbatim capture)

Received 2026-10-13; authority: figurativelycthulhu, Tech Lead. **The received text carried a signature block** ("Signed: figurativelycthulhu / Tech Lead" — recorded at capture). Executor-assigned ruling ID: **P-R13** (label: "Batch P Ratification Review Authority"; IDs are executor-assigned per the DECOR renumberability note — DECOR.md L30). This ruling accepts the reconciliation record and authorises the Ratification Review lifecycle stage (the first post-reconciliation stage of the P-R12 revised sequence).

Verbatim (as received; line breaks preserved):

```text
Batch P Ratification Review Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The Batch P reconciliation record is
accepted.

Reconciliation verdict:

RECONCILIATION COMPLETE
EVIDENCE PREPARED

is accepted as recorded.

The dispositions of:

- CS5
- P-S4 through P-S8
- xm8
- R2
- R3

are accepted as recorded.

Batch P Ratification Review is
authorised to commence.

Purpose:

- determine ratification readiness
- evaluate compliance with recorded
  authority
- evaluate PC1–PC7 evidence
- evaluate closure readiness
- produce a ratification
  recommendation

The review may create findings and
recommendations only.

The review may not:

- alter reconciliation dispositions
- create new implementation work
- reopen accepted execution streams

Expected sequence:

Ratification Review

↓

Ratification

↓

Closure

↓

HITL-3 Completion Determination

↓

ECOS Readiness Determination

Signed:

figurativelycthulhu
Tech Lead
```

Disposition mapping:

| Element | Disposition |
|---|---|
| Reconciliation record acceptance | **RESOLVED by P-R13** — "The Batch P reconciliation record is accepted." The verdict "RECONCILIATION COMPLETE / EVIDENCE PREPARED" "is accepted as recorded." The reconciliation report (`reconciliation-report.md`; §17.1) is now an authority-accepted record; its dispositions carry acceptance status entering the review stage. |
| Directed dispositions accepted as recorded | CS5 (Closed Not Exercised), P-S4 through P-S8 (Accepted As Observed), xm8 (CLOSED — resolved through the P7 provenance freeze, frozen digest `72586f2b…8c6`), R2 and R3 (ratified as recorded drift with recorded owners) "are accepted as recorded." The review may not alter them (prohibition 1). |
| Ratification Review commencement | **AUTHORISED** — "Batch P Ratification Review is authorised to commence." Purpose (verbatim, five objectives): determine ratification readiness; evaluate compliance with recorded authority; evaluate PC1–PC7 evidence; evaluate closure readiness; produce a ratification recommendation. Powers: "The review may create findings and recommendations only." Prohibitions (verbatim): may not alter reconciliation dispositions; create new implementation work; reopen accepted execution streams. |
| Expected sequence | **Confirmed** — Ratification Review → Ratification → Closure → HITL-3 Completion Determination → ECOS Readiness Determination (identical to the P-R12 revised tail; the P-R5/P-R11 tails remain superseded). |
| Governing set | **Not restated by the ruling** — the received text carries no "bounded by" section; the review executes under the ruling's own bounds (the five purposes, the powers sentence, and the three prohibitions) plus the Fugue Governance Core v1.0. The absence is recorded faithfully; nothing is invented. |

Posture notes:

- P-R13 is the first post-reconciliation authority act: with it, the acceptance chain runs P1→P-R3, P2→P-R5, P3→P-R7, P4+P4.5→P-R9, P5→P-R10, P6→P-R11, P7→P-R12, reconciliation→P-R13 — every produced record down to the reconciliation report now carries a recorded acceptance.
- The three prohibitions are review-scoped: the review adds no dispositions, no work, and no stream re-openings; the reconciliation dispositions are consumed as accepted-as-recorded inputs.
- No standing item remains open entering the review (standing items 2 and 4 resolved at reconciliation; the ruling introduces no new outstanding items).
- Standing pauses untouched: "no ADR-RX-01 implementation" in force; protected-area rules; O-R10 binds; P-S1/P-S2 expire with Batch P closure per their own terms.

Registry propagation: P-R13 row + note added to `DECOR.md`; charter-level dispositions recorded at `CHARTER_EVALUATION.md` §30 (ruling) and §31 (review execution); the review record is created at `conversation_history/HITL-3/Batch-P/RATIFICATION_REVIEW_RECORD.md`; working-state status line appended to `.fugue/state/active-tranche.md`; review-time digest verification captured at `tests/results/HITL-3/Batch-P/ratrev-digest-verification.txt`.

**Next steps (authority-bounded):** review execution under P-R13 (§18.2 to follow): inputs → review-time verification → compliance evaluation → PC1–PC7 evaluation → closure-readiness evaluation → ratification-readiness determination + recommendation → findings → confidence. Ratification and closure NOT performed — the review produces a recommendation only.

### 18.2 Ratification Review execution record (2026-10-13)

Review executed under P-R13 (§18.1) + Fugue Governance Core v1.0 (compatibility mode not active). Authoritative record: **`conversation_history/HITL-3/Batch-P/RATIFICATION_REVIEW_RECORD.md`** (this subsection is the chronology; the review record is the evidence). Charter-level dispositions: `CHARTER_EVALUATION.md` §30 (P-R13) and §31 (execution). No pre-existing ratification-review record existed (directory listing, 2026-10-13 — the Batch-P record directory held eight files, none named `RATIFICATION_REVIEW_RECORD.md`). No Fugue skill defines the Ratification Review stage (recorded finding of this session's skill-corpus search); the review executed under the ruling's own text plus the Governance Core, inventing no skill-phase structure beyond the five purposes.

**Review-time verification:** `shasum -a 256 tests/fixtures/mvp/lockdown_manifest.json` = `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6` — equals the frozen digest recorded by P7 (`P7_PROVENANCE_FREEZE_RECORD.md` §2 L65) and accepted by P-R12/P-R13; captured at `tests/results/HITL-3/Batch-P/ratrev-digest-verification.txt`. Corroborative only — the P7 captures remain primary. No suite re-run: the reconciliation-entry verification captures (xm8 lockdown 3 passed/409 subtests; corpus 5 passed/25 subtests) remain the recorded test evidence, and re-execution is outside the review's powers.

**Purpose 2 — compliance with recorded authority: COMPLIANT, 0 variance** (review record §3, per-ruling table). Every instrument checked against its recorded bound: P-S1/P-S2 scope and expiry (§7.2/§8.2; the single C1 act under P-S1; P2 under P-S2 with its own authority citations); P-R1–P-R12 bounds each honoured by their acts; the P-R2 docstring grant unexercised (no first contact; B8); P-R4 D1/D2 (single authoritative pipeline; optional transport; no CLI Mode B; no ECOS absorption); P-R5 xm8 scheduling honoured (no re-freeze during P3/P4; the late-stage freeze under P-R11); P-R6 D3–D6 + the Additional Constraint (both retrieval surfaces; `outputs/traces/` default; P3/P4 separation; evidential verbose/debug resolution — the A3.3 bound not exercised; trace-hash-driven retrieval); P-R8 corpus-assets-only bounds (grammar surfaces untouched); P-R9 P5 bounds (the assessment dispositions nothing); P-R10 preparation-not-commencement + ordering gate; P-R11 P7 bounds (five outputs; recommendations only; P7-scoped ownership); P-R12 reconciliation prohibitions. Standing constraints: "no ADR-RX-01 implementation" in force throughout (PAUSED-evidenced; A14); protected areas untouched; no git commits in any record; xm8 never silently corrected/ignored/removed (surfaced at every P1–P5 posture capture; loud correction under P-R11 with before/after evidence); O-R10 untriggered; charter non-goals respected. The two recorded notational observations (slice-composition B6; P-S2 citation locator B7) remain closed as recorded — not re-opened.

**Purpose 3 — PC1–PC7 evidence: EVIDENCED, chains verified** (review record §4). PC1 → P-R3 (§7.2; p1 artefacts); PC2 → P-R5 (§8.2; p2 artefacts incl. the live crossing); PC3 → P-R7 (§9.2; p3 artefacts; the A3.3 bound not needed); PC4 → P-R9 (§10.2; p4 artefacts); PC5 → P-R10 (assessment §5 chain re-answer); PC6 → execution-side honoured + reconciliation-side acts discharged by the accepted reconciliation record (B1–B4; A14); PC7 → every DECOR routed item and work item dispositioned (routing 12 rows, 0 UNKNOWN). Recorded claim boundaries carried, never silenced: operator-facing installed-CLI provider invocation (assessment §8 Premature 1; ECOS entry-debt register); no validation for arbitrary providers/models (DP-7).

**Purpose 4 — closure readiness: evidence prepared** (review record §5). Tranche evidence package complete; dispositions accepted-as-recorded (17 RECORDED · 1 PARTIAL-RECORDED · 0 UNRECORDED · 0 UNDECLARED · 1 DEFERRED, plus the directed/residual dispositions; routing 12/0 UNKNOWN); HITL-3 §3.6 condition 4 satisfied via the ratified-drift branch (B12 — the suite is not green and is not claimed green); capability-assessment condition discharged by the accepted P5 record. The closure-input contract's **Tier 6 (`ratification-record.md`) is REQUIRED for closure and is produced BY the Ratification authority act** (`tranche-closure-input-contract.md` L170–182) — deliberately NOT created by this review (never split or merge authority; Governance Core anti-hallucination rule 8).

**Purposes 1 and 5 — ratification readiness and recommendation:** determination — the evidence required for the ratification decision is prepared, sufficient, and stable (the reconciliation record, verdict, and directed dispositions are accepted as recorded by P-R13 itself; compliance 0 variance; PC chains verified; digest verified at review time). **RECOMMENDATION: READY FOR RATIFICATION** — recommendation only. Recorded caveats carried for the ratifying authority: suite not green (R2/R3 ratified recorded drift with recorded owners — Batch-M legacy deferred items; verification-suite owning authority); operator-facing installed-CLI provider invocation not evidenced (ECOS entry-debt register); live validation bounded to the recorded provider target (remote Ollama, `gemma4:12b`; skipped-stays-skipped); "no ADR-RX-01 implementation" in force; P-S1/P-S2 and the P-R2 grant expire with Batch P closure; future pinned-file changes require an authority-owned re-freeze (the frozen digest is the closure-provenance anchor).

**Findings (5, recorded — none creates scope, dispositions, or work):** F1 the Tier-6 record is the single remaining pre-closure artefact and is gap-by-design until the Ratification act; F2 review-time digest corroboration (live = frozen `72586f2b…8c6`); F3 the suite-not-green posture is stable and recorded — ratification readiness does not depend on suite greenness; F4 the provider-invocation boundary remains carried (ECOS register); F5 the P2 live gate remains environment-dependent for re-execution (the recorded live crossing stands as accepted evidence). No contradictions detected.

**Confidence: 45 (LOW)** — arithmetic: 0 +20 (every reviewed element traces to an accepted record; P-R13 acceptance) +10 (compliance 0 variance) +10 (PC chains verified) +5 (review-time digest corroboration); no negative signals. Decoupled from the authority decision (arithmetic and reasoning in the review record §8).

**not_touched / write inventory:** the review's writes are limited to this §18 record (§18.1 + §18.2) and the session-log status line; `CHARTER_EVALUATION.md` §30/§31; the DECOR P-R13 row + note; `.fugue/state/active-tranche.md` (status-line append); `RATIFICATION_REVIEW_RECORD.md`; and the digest capture `tests/results/HITL-3/Batch-P/ratrev-digest-verification.txt`. Code, tests, fixtures, configuration, grammar surfaces, `docs/architecture/`, `docs/design/`, `docs/adr/`, all other tranches' records — untouched. The reconciliation report and its dispositions are consumed as accepted-as-recorded and are NOT modified. No git commits.

**Next steps (authority-bounded):** Ratification is the next authority act — the tech lead's decision, recorded verbatim in programme records, producing the Tier-6 `ratification-record.md`. Closure, the HITL-3 Completion Determination, and the ECOS Readiness Determination follow per the P-R12/P-R13 expected sequences. This review performs none of them.

---

## 19. Ratification (2026-10-13)

### 19.1 P-R14 — Batch P Ratification Authority (verbatim capture)

Received 2026-10-13; authority: figurativelycthulhu, Tech Lead. **The received text carried a signature block** ("Signed: figurativelycthulhu / Tech Lead" — recorded at capture). Executor-assigned ruling ID: **P-R14** (label: "Batch P Ratification Authority"; IDs are executor-assigned per the DECOR renumberability note — DECOR.md L31). This ruling accepts the ratification-review record and its four determinations as recorded, ratifies HITL-3 Batch P: Governed Cluster Capability Completion, records the residual determinations, and authorises the Tier-6 `ratification-record.md` — the Ratification lifecycle stage of the P-R12 revised sequence.

Verbatim (as received; line breaks preserved):

```text
Batch P Ratification Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The Batch P Ratification Review Record
is accepted.

The findings, evaluations, and
recommendations contained within:

conversation_history/HITL-3/Batch-P/
RATIFICATION_REVIEW_RECORD.md

are accepted as recorded.

The following determinations are
accepted:

- Compliance with recorded authority:
  COMPLIANT

- PC1–PC7:
  EVIDENCED

- Closure-input evidence:
  COMPLETE

- Ratification readiness:
  READY FOR RATIFICATION

The dispositions previously accepted
through P-R13 remain unchanged.

No reconciliation disposition is
amended by this ruling.

---

Ratification Decision

I ratify HITL-3 Batch P:

Governed Cluster Capability Completion.

I accept the reconciliation findings,
the capability assessment findings,
the provenance-freeze findings,
and the recorded dispositions as the
authoritative record of Batch P.

This ratification accepts:

- P1 Unfencing
- P2 Provider-Backed Governed Execution
- P3 Trace Persistence and Retrieval
- P4 Packaging and Installed Reachability
- P4.5 HITL-3 Reference Corpus
- P5 Capability Assessment
- P6 Governance-Field Census
- P7 Provenance Freeze

as delivered and reconciled.

---

Residual Determinations

The following are accepted as recorded:

- xm8 CLOSED through the P7
  Provenance Freeze

- R2 RATIFIED AS RECORDED DRIFT

- R3 RATIFIED AS RECORDED DRIFT

- CS5 CLOSED NOT EXERCISED

- P-S4–P-S8 ACCEPTED AS OBSERVED

- ADR-RX-01 remains paused

No additional disposition is created
by this ruling.

---

Tier 6 Record

Authorise creation of:

ratification-record.md

as the authoritative Tier-6 record
required by the closure-input contract.

The record shall capture:

- findings accepted by authority
- ratification decision
- accepted dispositions
- authority attribution

It shall not create new findings.

---

Post-Ratification Sequence

Closure

↓

HITL-3 Completion Determination

↓

ECOS Readiness Determination

No implementation authority is created
by this ruling.

No new workstreams are authorised.

Signed:

figurativelycthulhu
Tech Lead
```

**Disposition mapping (ruling element → recorded effect):**

| Ruling element | Recorded effect |
|---|---|
| Decision — review record accepted | `RATIFICATION_REVIEW_RECORD.md` accepted in full — "The findings, evaluations, and recommendations contained within … are accepted as recorded."; the four determinations accepted as recorded (review record §6): Compliance with recorded authority: COMPLIANT; PC1–PC7: EVIDENCED; Closure-input evidence: COMPLETE; Ratification readiness: READY FOR RATIFICATION. |
| P-R13 dispositions unchanged | "The dispositions previously accepted through P-R13 remain unchanged." / "No reconciliation disposition is amended by this ruling." — the CS5, P-S4–P-S8, xm8, R2, and R3 dispositions stand exactly as accepted at §18.1. |
| Ratification Decision | "I ratify HITL-3 Batch P: Governed Cluster Capability Completion." — the reconciliation findings, the capability assessment findings, the provenance-freeze findings, and the recorded dispositions are accepted as the authoritative record of Batch P; the eight streams are accepted "as delivered and reconciled" (the received text names P4.5 "HITL-3 Reference Corpus" — captured as received; P-R12 named it "P4.5 HITL-3 Chord Reference Corpus"; never silently harmonised). |
| Residual Determinations | Accepted as recorded: xm8 CLOSED through the P7 Provenance Freeze; R2 RATIFIED AS RECORDED DRIFT; R3 RATIFIED AS RECORDED DRIFT; CS5 CLOSED NOT EXERCISED; P-S4–P-S8 ACCEPTED AS OBSERVED; ADR-RX-01 remains paused; "No additional disposition is created by this ruling." |
| Tier 6 Record | `ratification-record.md` authorised as the authoritative Tier-6 record required by the closure-input contract — capture subjects: findings accepted by authority; ratification decision; accepted dispositions; authority attribution; "It shall not create new findings." Created under this ruling's authority at `conversation_history/HITL-3/Batch-P/ratification-record.md`. |
| Post-Ratification Sequence | Closure → HITL-3 Completion Determination → ECOS Readiness Determination; "No implementation authority is created by this ruling." / "No new workstreams are authorised." |
| Signature block | Present ("Signed: figurativelycthulhu / Tech Lead") — recorded at capture; no signature line invented. |

**Posture notes (recording facts; no new dispositions):**

- The lifecycle chain now runs complete through Ratification: Entry → Charter Evaluation (§6) → P1–P7 execution (§7–§15) → Reconciliation (P-R12, §16–§17) → Ratification Review (P-R13, §18) → **Ratification (P-R14, this section)**.
- P-R14 does not close the tranche: Closure → HITL-3 Completion Determination → ECOS Readiness Determination remain later authority stages per the ruling's own post-ratification sequence; the tranche remains ACTIVE (`Status: ACTIVE` unchanged — DECOR.md L3; `.fugue/state/active-tranche.md` L16; `tranche-map.md` untouched).
- Record protection: on ratification, all Batch P programme records become protected — nominal protection, amendment only with explicit user approval (DECOR.md L115). The recording acts performed under P-R14's own authority — this §19 record, the Tier-6 `ratification-record.md`, the DECOR P-R14 row + note, `CHARTER_EVALUATION.md` §32–§33, the L6 status-line append, and the `.fugue/state/active-tranche.md` ratification status line — are the ratification event being recorded; amendment of any Batch P record beyond these acts requires explicit user approval.
- Standing pauses unchanged: "no ADR-RX-01 implementation" in force ("ADR-RX-01 remains paused" — ruling §Residual Determinations; never treated as lifted). P-S1/P-S2 remain bounded to Batch P and expire with Batch P closure (a closure event, not a ratification act); the P-R2 docstring grant remains unexercised and Batch-P-bounded.
- Fidelity note: the received ruling names P4.5 "HITL-3 Reference Corpus"; P-R12 named the stream "P4.5 HITL-3 Chord Reference Corpus". Captured as received — never silently harmonised.
- Registry propagation: DECOR.md P-R14 row + note; `CHARTER_EVALUATION.md` §32 (ruling disposition) + §33 (Tier-6 record creation); `.fugue/state/active-tranche.md` ratification status line; the L6 status-line append (this file); the Tier-6 record at `conversation_history/HITL-3/Batch-P/ratification-record.md`.

**not_touched / write inventory:** the ratification capture's writes are limited to this §19 record (§19.1 + §19.2), the L6 status-line append, the Tier-6 `ratification-record.md` (created under the ruling's own authorisation), the DECOR P-R14 row + note, `CHARTER_EVALUATION.md` §32–§33, and the `.fugue/state/active-tranche.md` ratification status line. Code, tests, fixtures, configuration, grammar surfaces, `docs/architecture/`, `docs/design/`, `docs/adr/`, all other tranches' records — untouched. No reconciliation record, accepted evidence record, or disposition is modified. No git commits.

**Next steps (authority-bounded):** Closure is the next authority stage — the tech lead's decision, recorded verbatim in programme records; it consumes the reconciliation findings as accepted evidence and never independently re-ratifies (`tranche-closure-input-contract.md` L170–182). Then the HITL-3 Completion Determination, then the ECOS Readiness Determination, per the P-R14 post-ratification sequence. This capture performs none of them.

### 19.2 Chronology of the ratification event (2026-10-13)

1. 2026-10-12 — tranche opened (DECOR-X.9.1; P-S1–P-S3 standing rules; charter evaluation of CS1–CS5 READY WITH RECORDED RISKS, §6).
2. 2026-10-12/13 — execution streams P1, P2, P3, P4, P4.5, P5, P6, and P7 executed and accepted under P-R1–P-R11 (§7–§15).
3. 2026-10-13 — P-R12 ruled the execution phase complete (eight streams accepted by name), authorised Batch P Reconciliation (§16.1); reconciliation executed under P-R12 + fugue-reconcile — `reconciliation-report.md` created, readiness PASS, every declared/directed/residual item explicitly dispositioned (§17).
4. 2026-10-13 — P-R13 accepted the reconciliation record, its verdict, and the directed dispositions as recorded and authorised the Batch P Ratification Review (§18.1); the review executed — compliance 0 variance, PC1–PC7 chains verified, closure-input evidence complete, recommendation READY FOR RATIFICATION, five findings (§18.2; `RATIFICATION_REVIEW_RECORD.md`).
5. 2026-10-13 — **P-R14 received SIGNED** (§19.1): the review record and its four determinations accepted as recorded; **HITL-3 Batch P RATIFIED** ("I ratify HITL-3 Batch P: Governed Cluster Capability Completion."); residual determinations accepted as recorded; the Tier-6 `ratification-record.md` authorised and created under the ruling's authority; registry updates performed (DECOR P-R14 row + note; `CHARTER_EVALUATION.md` §32–§33; L6 status line; active-tranche ratification status line). The tranche remains ACTIVE pending Closure; no implementation authority created; no new workstreams authorised.

**Boundary of this §19 record:** the capture performs the ratification recording and nothing else. It does not close, archive, or retire the tranche; it amends no reconciliation disposition; it creates no findings, dispositions, or work; and it performs no lifecycle act beyond those authorised by P-R14 itself. No git operations performed.

---

## 20. Tranche Closure (2026-10-13)

### 20.1 P-R15 — Batch P Closure Authority (verbatim capture)

Received 2026-10-13; authority: figurativelycthulhu, Tech Lead. **The received text carried a signature block** ("Signed: figurativelycthulhu / Tech Lead" — recorded at capture). Executor-assigned ruling ID: **P-R15** (label: "Batch P Closure Authority"; IDs are executor-assigned per the DECOR renumberability note — DECOR.md L31). This ruling accepts the Batch P Ratification Record as authoritative (no reconciliation disposition amended; no ratification finding amended; no implementation work authorised; no new workstreams created), authorises Batch P Closure to commence, names the closure inputs (seven, with the Tier-6 `ratification-record.md` among them), sets the five expected outputs, directs the closure objective (determine CLOSED or CLOSED WITH RECORDED VARIANCE based solely on the accepted evidence and ratified record), and fixes the post-closure sequence — the Closure lifecycle stage of the P-R14 post-ratification sequence.

Verbatim (as received; line breaks preserved, including the ruling's broken-line numbered-output format):

```text
Batch P Closure Authority

Authority:
figurativelycthulhu
Tech Lead

Decision:

The Batch P Ratification Record is
accepted.

The ratification decision recorded in:

conversation_history/HITL-3/Batch-P/
ratification-record.md

is accepted as authoritative.

The findings, dispositions, and
authority decisions previously accepted
through reconciliation and ratification
remain unchanged.

No reconciliation disposition is
amended by this ruling.

No ratification finding is amended by
this ruling.

No implementation work is authorised
by this ruling.

No new workstreams are created by
this ruling.

---

Closure Authority

Batch P Closure is authorised to
commence.

Purpose:

- record tranche closure
- transition tranche state
- preserve authoritative records
- produce closure artefacts
- establish closure disposition

Closure may:

- consume ratification-record.md
  as the Tier-6 closure input

- produce closure records

- update tranche state

- update closure chronology

- determine whether Batch P is
  successfully closed

Closure may not:

- reopen implementation work

- reopen reconciliation

- reopen ratification

- alter accepted dispositions

- create new capability work

- create new authority grants

---

Closure Inputs

The closure stage shall consume:

- Batch P charter
- Batch P capability assessment
- Batch P provenance freeze record
- Batch P reconciliation report
- Batch P ratification review record
- Batch P ratification record
- accepted programme records

No additional evidence gathering is
required unless a contradiction is
found.

---

Expected Outputs

Closure shall produce:

1.
Closure Report

2.
Closure Authority Record

3.
Final Batch P Disposition

4.
Updated tranche state

5.
Closure Recommendation regarding
HITL-3 completion readiness

Closure shall not perform:

- HITL-3 Completion Determination

- ECOS Readiness Determination

Those remain subsequent authority stages.

---

Closure Objective

Determine whether:

HITL-3 Batch P
Governed Cluster Capability Completion

may be recorded as:

CLOSED

or

CLOSED WITH RECORDED VARIANCE

based solely on the accepted evidence
and ratified record.

---

Post-Closure Sequence

Closure

↓

HITL-3 Completion Determination

↓

ECOS Readiness Determination

Execution remains bounded by:

- Batch P charter
- DECOR-X.9.1
- accepted reconciliation
- accepted ratification
- standing constraints
- recorded tranche history

No authority beyond closure is granted
by this ruling.

Signed:

figurativelycthulhu
Tech Lead
```

| Ruling element | Recorded effect |
|---|---|
| Decision — ratification record accepted | `ratification-record.md` accepted — "The ratification decision recorded in: conversation_history/HITL-3/Batch-P/ ratification-record.md is accepted as authoritative." With this acceptance the lifecycle chain is complete through Closure commencement: P1→P-R3, P2→P-R5, P3→P-R7, P4+P4.5→P-R9, P5→P-R10, P6→P-R11, P7→P-R12, reconciliation→P-R13, review→P-R14, **ratification→P-R15**. "The findings, dispositions, and authority decisions previously accepted through reconciliation and ratification remain unchanged." |
| Non-actions (verbatim, binding) | "No reconciliation disposition is amended by this ruling." / "No ratification finding is amended by this ruling." / "No implementation work is authorised by this ruling." / "No new workstreams are created by this ruling." |
| Closure Authority | Batch P Closure authorised to commence — purpose verbatim (record tranche closure; transition tranche state; preserve authoritative records; produce closure artefacts; establish closure disposition); powers (consume `ratification-record.md` as the Tier-6 closure input; produce closure records; update tranche state; update closure chronology; determine whether Batch P is successfully closed); prohibitions (reopen implementation work; reopen reconciliation; reopen ratification; alter accepted dispositions; create new capability work; create new authority grants). |
| Closure Inputs | Seven named: Batch P charter; Batch P capability assessment; Batch P provenance freeze record; Batch P reconciliation report; Batch P ratification review record; Batch P ratification record; accepted programme records — "No additional evidence gathering is required unless a contradiction is found." |
| Expected Outputs | 1. Closure Report → `closure-record.md` (Phase 10) + `TRANCHE_CLOSURE_REPORT.md` (Phase 14 verification); 2. Closure Authority Record → `closure-authority-record.md` (Phase 12); 3. Final Batch P Disposition → `closure-record.md` §Final Closure Decision + `prior-tranche.md` §Final Disposition + `tranche-map.md` closed marker; 4. Updated tranche state → Phase 13 state retirement (after Phase 2 verbatim preservation); 5. Closure Recommendation regarding HITL-3 completion readiness → recommendation-only (closure never performs the HITL-3 Completion Determination). |
| Closure shall not perform | HITL-3 Completion Determination; ECOS Readiness Determination — "Those remain subsequent authority stages." |
| Closure Objective | Determine whether HITL-3 Batch P Governed Cluster Capability Completion may be recorded as CLOSED or CLOSED WITH RECORDED VARIANCE "based solely on the accepted evidence and ratified record." |
| Post-Closure Sequence | Closure → HITL-3 Completion Determination → ECOS Readiness Determination. Bounded by the Batch P charter, DECOR-X.9.1, accepted reconciliation, accepted ratification, standing constraints, and recorded tranche history; "No authority beyond closure is granted by this ruling." |
| Signature block | Present ("Signed: figurativelycthulhu / Tech Lead") — recorded at capture; no signature line invented. |

**Posture notes (recording facts; no new dispositions):**

- **Capture-before-execute:** this §20 record (§20.1 now; §20.2 chronology after the closure run), the L6 status-line append, the DECOR P-R15 row + note, and `CHARTER_EVALUATION.md` §34 land before any closure phase executes; the §20.2 chronology and `CHARTER_EVALUATION.md` §35 land after. No closure artefact exists yet (directory listing).
- **Authority in hand before the recommendation (Batch-O shape):** P-R15 grants the closure authority before the Phase 10/11 recommendation is produced — the closure run records the recommendation and executes the Phase 12/13 recording and retirement under this received authority (precedent: Batch-O closure-authority-record.md §Closure Decision; Batch-N TRANCHE_CLOSURE_REPORT.md §3 status paragraph).
- **Inputs consumed as recorded evidence:** closure consumes the seven named records and the accepted programme records — no test re-runs are performed (the P7 freeze captures and the reconciliation-entry verification captures remain the recorded test evidence; `tests/results/HITL-3/Batch-P/p7-refreeze-script.py` is destructive and is never executed by closure); no git operations; no code changes; no provider-backend dependency (the P2 live crossing evidence remains the recorded live evidence).
- **Executor observation (recorded, not silently applied):** DECOR.md receives the P-R15 row + note as this ruling's capture — and no post-closure amendment: Batch-N/DECOR.md and Batch-O/DECOR.md were not amended at their closures (both retain their opening-era Status lines and carry no closure notes — verified by file inspection 2026-10-13); DECOR.md is protected post-ratification (DECOR.md L115; amendment only with explicit user approval); and the ruling's Expected Outputs list names no DECOR edit. The final disposition is carried by `tranche-map.md`, `prior-tranche.md`, `closure-record.md`, and `TRANCHE_CLOSURE_REPORT.md`.
- **Standing pauses unchanged:** "no ADR-RX-01 implementation" in force (never treated as lifted); P-S1/P-S2 expire with Batch P closure — this closure is that event (post-closure cluster execution/activation and unfencing require separate recorded authority); the P-R2 docstring grant remains unexercised and expires with Batch P.
- **Registry propagation:** DECOR.md P-R15 row + note; `CHARTER_EVALUATION.md` §34 (commencement disposition; §35 execution disposition post-run); the L6 status-line append (this file); session-log §20.2 chronology (post-execution).

**not_touched / write inventory:** the closure-authority capture's writes are limited to this §20.1 record, the L6 status-line append, the DECOR P-R15 row + note, and `CHARTER_EVALUATION.md` §34. Code, tests, fixtures, configuration, grammar surfaces, `docs/architecture/`, `docs/design/`, `docs/adr/`, all other tranches' records — untouched. No reconciliation record, ratification record, review record, or accepted evidence record is modified. No git operations.

**Next steps (authority-bounded):** the closure run executes fugue-tranche-closure v1.0 (Phases 1–14) bound by the Fugue Governance Core v1.0 under P-R15's verbatim bounds — Phase 2 preserves the working state verbatim before any Phase 12/13 mutation; the Phase 11 recommendation is recorded; the Phase 12 recording and Phase 13 retirement execute under the received authority. The HITL-3 Completion Determination and the ECOS Readiness Determination are NOT performed by closure — they remain subsequent authority stages per the ruling's post-closure sequence.

### 20.2 Chronology of the closure event (2026-10-13)

1. 2026-10-12 — tranche opened (DECOR-X.9.1; TIER-1 charter; A1/A2/A3 captured verbatim; transition confidence 60 MEDIUM); charter evaluation of CS1–CS5 executed — READY WITH RECORDED RISKS, accepted by P-R1 with commencement of P1 (§6–§7).
2. 2026-10-12/13 — execution streams P1, P2, P3, P4, P4.5, P5, P6, and P7 executed and accepted under P-R1–P-R11 (§7–§15); P-R12 ruled the execution phase complete — eight streams accepted by name — and authorised Batch P Reconciliation (§16.1).
3. 2026-10-13 — reconciliation executed under P-R12 + fugue-reconcile — `reconciliation-report.md` created, readiness PASS, every declared/directed/residual item explicitly dispositioned, verdict RECONCILIATION COMPLETE — EVIDENCE PREPARED (§17).
4. 2026-10-13 — P-R13 accepted the reconciliation record and authorised the Ratification Review; the review executed — compliance 0 variance, PC1–PC7 chains verified, recommendation READY FOR RATIFICATION, five findings (§18); P-R14 RATIFIED HITL-3 Batch P and the Tier-6 `ratification-record.md` was created under the ruling's own authorisation (§19).
5. 2026-10-13 — **P-R15 received SIGNED** (§20.1): the ratification record accepted as authoritative; Batch P Closure authorised to commence; capture-before-execute performed (this §20.1 record, the L6 status-line append, the DECOR P-R15 row + note, and `CHARTER_EVALUATION.md` §34 — no closure artefact existed at capture).
6. 2026-10-13 — **closure executed** under P-R15 + fugue-tranche-closure v1.0 (Fugue Governance Core v1.0): Phase 1 readiness PASS — all seven P-R15 closure inputs present, all ten mandatory closure questions answerable, no contradiction found, so no additional evidence gathering was performed; Phase 2 preserved five working-state files verbatim at `conversation_history/HITL-3/Batch-P/state/` (diff-verified; the `startup-report.md`/`initial-decor.md` absences recorded as recorded-by-design Batch-O-era retirements); Phases 3–11 produced the historical interpretation (`closure-record.md`, fifteen sections — recommendation **CLOSE**; the P-R15 closure-objective determination **CLOSED**, not CLOSED WITH RECORDED VARIANCE, with the reasoning recorded and nothing upgraded) and the successor artefacts (`SUCCESSOR_INPUTS.md`; `SUCCESSOR_TRANCHE_CHARTER.md` — Status: DRAFT, Authority: NOT APPROVED, identity TBD BY AUTHORITY; the formation-procedure absence recorded); Phase 12 recorded the authority (`closure-authority-record.md`; this §20.2; the active-tranche closure status line); Phase 13 verified the archive, wrote the Batch P `prior-tranche.md` (superseding the Batch-O-era file losslessly), retired the tranche-local working state (`active-tranche.md`, `tranche-decor.md`, `tranche-open-report.md`, `tranche-reconcile-report.md` deleted after preservation verification), and updated `tranche-map.md` (Batch P `[>]` → `[✓]` CLOSED); Phase 14 verified and produced `TRANCHE_CLOSURE_REPORT.md`; `CHARTER_EVALUATION.md` §35 records the execution disposition. **HITL-3 Batch P — Governed Cluster Capability Completion — is CLOSED.** The HITL-3 Completion Determination and the ECOS Readiness Determination remain subsequent authority stages (P-R15 post-closure sequence); no implementation authority is created by the closure; no new workstreams are authorised; no git operations performed.