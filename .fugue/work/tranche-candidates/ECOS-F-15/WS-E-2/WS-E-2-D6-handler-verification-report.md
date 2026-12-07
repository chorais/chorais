# WS-E-2-D6 — Handler Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 (COMMISSIONED) §4, deliverable D6 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 §8; ADDENDUM-01 structure (WS-E-1) §2 D6, §3, §4 applied to WS-E-2 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-2 Handler Framework & Registration
- **Status:** CANDIDATE — verification evidence attached, awaiting Authority acceptance gate (commission §12: COMPLETE · ACCEPTED is an Authority act)
- **Realisation:** `lattice/internal/stimulus/behaviour/verify.go` — `Verification`, `Verify`, `Defects`, `Disclosures`, sections `Runtime`/`Coverage`/`Policy` (plus the WS-E-1 family sections carried through `family.Verify`)
- **Verification basis:** commission AC-E2-1..AC-E2-10; golden RAT-E2-G1..G5; dark RAT-E2-D1..D4; failure RAT-E2-F1..F5; WS-E-1-REVIEW-01 Condition C-1

---

## 1. Report generator of record

`Verify(rt)` produces the deterministic runtime conformance report. Findings compose in fixed order:

1. **Family layer** — `family.Verify` over the registry and the runtime's registered contracts (outcome matrices, retention declarations, replay guarantees, handler-contract conformance — the WS-E-1 verification, re-executed against the live runtime state).
2. **Registry identity** (`SectionRuntime`, rule `WS-E2-C1`) — duplicate contract names would make the D5 registry of record ambiguous (Condition C-1; registration already refuses them — the check is independent defense).
3. **Outcome-class coverage** (`SectionCoverage`, rule `AC-E2-8`) — all four adopted classes must be represented across registered contracts.
4. **Retention policy floors** (`SectionPolicy`, rule `RL-2`) — undershoot re-checked over the current registry.

Identical runtimes produce identical reports in identical order (`TestRuntimeEvidenceDeterministic`: DeepEqual on both ledger evidence and verification findings over an independent construction — AC-E2-10).

**Live result over the WS-E-1 production contract set (13 contracts, F-1..F-8 served) plus the runtime dead-letter contract:** `Defects()` empty; disclosures only — the WS-E-1 estate disclosures carried through (F-3 SIF-9 contract-only routing; F-7 pre-emission formality). Evidence: `TestACE28AllOutcomeClassesRepresented` (full set defect-free; minimal set reported missing exactly `Candidate` and `Governed`).

## 2. Acceptance criteria disposition (commission §8)

| Criterion | Status | Evidence |
|---|---|---|
| AC-E2-1 Handler registration operational | **SATISFIED** | `Runtime.Register` + construction self-registration; RAT-E2-G1 PASS |
| AC-E2-2 Family conformance operational | **SATISFIED** | `family.ValidateContract` gate at every registration; RAT-E2-G2, F1/F2/F3/F5 refusals PASS (D2 pack) |
| AC-E2-3 Dispatch Ledger operational | **SATISFIED** | `DispatchLedger` + `MemoryLedger`; RAT-E2-G3 PASS (D3 pack) |
| AC-E2-4 Dead-Letter Handler operational | **SATISFIED** | both unrouted and failed paths dead-letter; RAT-E2-G4 PASS (D4 pack) |
| AC-E2-5 Replay floors enforced | **SATISFIED** | construction + registration gates; RAT-E2-G5 PASS (D5 pack) |
| AC-E2-6 Lineage floors enforced | **SATISFIED** | RL-1 at contract, provider and runtime pre-check; RAT-E2-F3 PASS (D5 §4) |
| AC-E2-7 No silent outcomes exist | **SATISFIED** | every dispatch produces an explicit classified record; failures/unroutes escalate one bounded hop; TestRATE2F4 PASS |
| AC-E2-8 All outcome classes represented | **SATISFIED** | `SectionCoverage` finding when absent; TestACE28 PASS |
| AC-E2-9 No replay undershoot exists | **SATISFIED** | RL-2 at construction/registration/report; RAT-E2-G5, F2 PASS |
| AC-E2-10 Framework suitable for WS-E-3+ | **SATISFIED** | deterministic evidence (`TestRuntimeEvidenceDeterministic`); contract foundation fully executable; provider seam open for store-backed ledgers |

No criterion skipped; no criterion NOT SATISFIED.

## 3. Test evidence inventory (17/17 PASS)

| Commission test | Result | Subject |
|---|---|---|
| RAT-E2-G1 Handler registration | PASS | registration, activation, registry of record |
| RAT-E2-G2 Conforming handler accepted | PASS | delivered record: F-1 declared class, RET-2 |
| RAT-E2-G3 Dispatch ledger records outcome | PASS | Candidate record: RET-4, RL-1 fields populated |
| RAT-E2-G4 Dead-letter routing | PASS | both paths; bounded escalation; lineage preservation |
| RAT-E2-G5 Replay floor enforcement | PASS | RL-2 undershoot refused; excess accepted; default accepted |
| RAT-E2-D1 Transient family | PASS | RET-1 trace, nil lineage legal for non-durable |
| RAT-E2-D2 Historical-by-derivation | PASS | F-2 derivation binding at family floor |
| RAT-E2-D3 Aggregate-only family | PASS | RET-2 aggregate posture |
| RAT-E2-D4 Governed family RT-4 outputs | PASS | Governed outcome at RET-4 |
| RAT-E2-F1 Unknown outcome class | PASS | refused `AC-E1-9` |
| RAT-E2-F2 Replay floor undershoot | PASS | handler-level + deployment-level refused `RL-2` |
| RAT-E2-F3 Durable outcome missing lineage | PASS | refused `RL-1` (registration + provider) |
| RAT-E2-F4 Silent outcome | PASS | HR-1 refusal + explicit Failed record on runtime failure |
| RAT-E2-F5 Illegal family outcome | PASS | Candidate on F-5 refused `AC-E1-1` |
| WSEReviewC1 Duplicate contract name refused | PASS | Condition C-1 remediation, rule `WS-E2-C1` |
| ACE28 All outcome classes represented | PASS | coverage finding + defect-free full set |
| RuntimeEvidenceDeterministic | PASS | identical runtimes → identical evidence |

Commands: `go test ./internal/stimulus/behaviour/` PASS (0.2s); `go build ./... && go test ./...` full-suite green — stimulus and family suites untouched (family 15/15).

## 4. Findings section (ADDENDUM-01 classification discipline)

Every finding classified; no ambiguous classification permitted.

- **DISCLOSED ACCEPTABLE DIFFERENCE** — foreign-handler classification limit: a dispatcher pre-loaded with handlers on a later-bound type (not registered through the runtime) degrades delivered-outcome classification to the Operational fallback rather than guessing. Documented in `runtime.go` (`typeContracts` doc) and D1 §4. No conformance path is bypassed; the sanctioned path is runtime registration.
- **DISCLOSED ACCEPTABLE DIFFERENCE** — WS-E-1 estate disclosures carried through verification unchanged (F-3 SIF-9 contract-only routing; F-7 pre-emission formality). Not WS-E-2 findings; restated for completeness.
- **No ARCHITECTURE DEFECT, CONFORMANCE DEFECT or DOCUMENTATION DEFECT is open at WS-E-2.** The WS-E-1 review's Condition C-1 is remediated in this milestone (rule `WS-E2-C1`, dual-enforced at registration and verification); Condition C-2 (tracked F-3 routing) remains a WS-E-1-estate disclosure, not reopened here.

## 5. Cross-artefact validation (ADDENDUM-01 §3 applied)

- **Family → Outcome** — every served family mapped through the runtime contract set; no orphan family (all F-1..F-8 served by the production set); no orphan outcome class (AC-E2-8 finding when absent).
- **Family → Retention** — every family assigned retention behaviour (policy declaration or doctrine default); no undefined retention behaviour (policy floor validation refuses none-by-default gaps at construction).
- **Family → Replay** — every family's guarantee floor-checked against effective retention with its satisfaction mechanism (`family.CheckFloor`); satisfaction mechanism is the family's own doctrine declaration (WS-E-1-D4).
- **Handler → Outcome** — every handler declares its output class at registration (`family.ValidateContract`); every output class is legal for its family at dispatch time (`recordFor` classifies only from the validated declaration; unknown/illegal classes cannot enter the runtime).

## 6. Boundary validation (ADDENDUM-01 §4 applied)

- **Behaviour boundary** — Candidate ≠ Governed ≠ Operational ≠ Observational: classes are distinct enum values validated against family matrices; the dead-letter disposition is Operational only (F-5 prohibits Candidate and Governed — `TestRATE2F5`).
- **Governance boundary** — runtime does not govern: the package contains no governance decision code; candidates only propose (delivered candidate-class records are classifications of the handler's declared output, not governance acts); governed outcomes reflect handler contracts serving F-6/F-3 observation, never runtime judgement.
- **Retention boundary** — signals remain non-record classes (the ledger records dispatch facts, never signal payloads); record-class retention unaffected (`RET-*` identifiers only; RT-1..RT-9 Repository Truth untouched); no retention rule alters MUT-1..8 (the ledger holds no mutation path over the repository estate).

## 7. Acceptance gate posture (commission §12)

- All Golden tests pass (G1..G5)
- All Dark tests pass (D1..D4)
- All Failure tests pass (F1..F5)
- All AC-E2-* criteria pass (§2)
- Replay Guarantees, Retention Classes and Outcome Classes are actively enforced by the runtime (construction, registration, dispatch and report-time enforcement — D5 §1)

The executor records WS-E-2 as **implementation complete, evidence attached**. The gate COMPLETE · ACCEPTED is an Authority act and is deliberately not exercised here.

*End of WS-E-2-D6.*
