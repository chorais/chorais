# IR-D10 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does the realisation satisfy the full acceptance battery IRT-1..IRT-32 and discharge the release gates IP-G1..IP-G9, with no architectural constraint breached?

## 2. Acceptance battery — executor self-assessment

All tests reside in `internal/iceberg/iceberg_test.go` (IRT-1..20) and `internal/iceberg/trigger_test.go` (IRT-21..32) and run under `go test ./internal/iceberg/...` — **all passing**. These results are the *executor's evidence*; acceptance authority remains with the Authority.

| Test | Requirement exercised | Result |
|---|---|---|
| IRT-1 | Preservation classification completeness: classes A–F assigned and persisted per artefact kind through the fail-closed profile map | PASS (`TestIRT1PreservationClassificationCompleteness`) |
| IRT-2 | Trigger precedence: conflicting triggers resolve by ATP precedence; same input → same result | PASS (`TestIRT2TriggerPrecedence`) |
| IRT-3 | Fail-closed resolution: malformed instruction → explicit typed failure, no archival action | PASS (`TestIRT3MalformedInstructionFailsClosed`) |
| IRT-4 | Current truth protection: superseded chain — historical truth disclosed, current truth served | PASS (`TestIRT4CurrentTruthProtection`) |
| IRT-5 | Retired chain preservation: retirement closes, nothing deleted | PASS (`TestIRT5RetiredChainPreservation`) |
| IRT-6 | RH-1 current-state rehydration accurate | PASS (`TestIRT6CurrentStateRehydration`) |
| IRT-7 | RH-2 historical state reconstruction accurate | PASS (`TestIRT7HistoricalStateRehydration`) |
| IRT-8 | RH-3 replay rehydration: replay identity preserved, variance NONE | PASS (`TestIRT8ReplayRehydrationRegistry`) |
| IRT-9 | RH-4 evidence rehydration without operational state | PASS (`TestIRT9EvidenceRehydration`) |
| IRT-10 | RH-5 lineage rehydration complete | PASS (`TestIRT10LineageRehydration`) |
| IRT-11 | RP-1 registry replay: equivalent inputs → equivalent resolution (incl. dark identifiers) | PASS (`TestIRT11RegistryReplayVarianceNone`) |
| IRT-12 | RP-1 understanding replay: equivalent inputs → equivalent understanding | PASS (`TestIRT12UnderstandingReplayVarianceNone`) |
| IRT-13 | Corruption detection: tampered artefact → UNRECOVERABLE explicitly, no reconstruction | PASS (`TestIRT13CorruptionDisclosedNotReconstructed`) |
| IRT-14 | Preservation catalogue integrity: custody fully reconstructs from transitions, fail-closed on divergence | PASS (`TestIRT14CatalogueRebuildsFromTransitions`) |
| IRT-15 | WS-I readiness: DR-1..DR-10 complete, live DENIED evidence on DR-6/DR-7 | PASS (`TestIRT15ReadinessReport`) |
| IRT-16 | Trust seams present and fail-closed (no hook grants anything) | PASS (`TestIRT16HooksFailClosed`) |
| IRT-17 | No encryption implemented: no cipher/key imports anywhere in the package | PASS (`TestIRT17NoCryptography`) |
| IRT-18 | No federation introduced: no net/network imports | PASS (`TestIRT18NoNetworkNoFederation`) |
| IRT-19 | Replay variance: registry variance NONE and understanding variance NONE | PASS — exercised by the same assertions as IRT-11/IRT-12; the in-test annotations name IRT-8/IRT-19, IRT-11/IRT-19 and IRT-12/IRT-19 jointly (`iceberg_test.go`) |
| IRT-20 | Preservation follows consequence: all artefact classes obey taxonomy rules | PASS (`TestIRT20PreservationFollowsConsequence`) |
| IRT-21 | Trigger precedence dominance: T1..T6 simultaneous → T1 wins, deterministic | PASS (`TestIRT21TriggerPrecedenceDominance`) |
| IRT-22 | Governance hold overrides retention: hold effective, no archival downgrade | PASS (`TestIRT22GovernanceHoldOverridesRetention`) |
| IRT-23 | Closure cannot override hold: held artefact remains held, archive suppressed | PASS (`TestIRT23ClosureCannotOverrideHold`) |
| IRT-24 | Retirement + hold composition: lifecycle Retired, access Held — no state collapse | PASS (`TestIRT24RetirementAndHoldComposition`) |
| IRT-25 | Supersession + hold composition: single effective preservation state | PASS (`TestIRT25SupersessionAndHoldComposition`) |
| IRT-26 | Duplicate trigger determinism: identical duplicates deduplicate; conflicting duplicates refused | PASS (`TestIRT26DuplicateTriggerDeterminism`) |
| IRT-27 | Circular preservation instruction: INVALID, explicit refusal, no archival action | PASS (`TestIRT27CircularPreservationInstruction`) |
| IRT-28 | Contradictory authority instruction (preserve-forever + not-preserved): INVALID, fail closed | PASS (`TestIRT28ContradictoryAuthorityInstruction`) |
| IRT-29 | Unknown trigger type: INVALID, fail closed, no fallback classification | PASS (`TestIRT29UnknownTriggerType`) |
| IRT-30 | Missing precedence information: INVALID, fail closed | PASS (`TestIRT30MissingPrecedenceInformation`) |
| IRT-31 | Trigger replay consistency: equivalent trigger set → equivalent archival outcome, variance NONE | PASS (`TestIRT31TriggerReplayConsistency`) |
| IRT-32 | Catalogue captures trigger-resolution lineage: all inputs, winner, resulting state, transition history | PASS (`TestIRT32CatalogueCapturesTriggerResolutionLineage`) |

## 3. Release gates

| Gate | Discharge evidence |
|---|---|
| **IP-G1** Preservation Catalogue operational | Catalogue admits, records, rebuilds and exports wire-grade (`IR-D1`; IRT-1, IRT-13, IRT-14, IRT-32) |
| **IP-G2** Trigger Engine operational | T1..T6 deterministic, fail-closed resolution with full negative battery (`IR-D2`; IRT-2, IRT-3, IRT-21..IRT-31) |
| **IP-G3** Rehydration operational | RH-1..RH-5 entitlement-gated, access-gated, integrity-checked (`IR-D4`; IRT-6..IRT-10, IRT-13, IRT-16) |
| **IP-G4** Replay Preservation operational | RP-1 verified at variance NONE; RP-2..RP-4 tiers carried (`IR-D6`; IRT-8, IRT-11, IRT-12, IRT-19) |
| **IP-G5** WS-S hook points present | Four fail-closed seams composed into every Service (`IR-D9`; IRT-16, IRT-17, IRT-18) |
| **IP-G6** DR readiness demonstrable | Live DR-1..DR-10 readiness report with computed evidence (`IR-D8`; IRT-15) |
| **IP-G7** Acceptance battery passing | `go build ./...`, `go vet ./internal/iceberg/...`, `go test ./internal/iceberg/...` clean; broader `go test ./internal/... ./sdk/...` green |
| **IP-G8** Trigger conflict battery | IRT-21..IRT-32 all passing (`trigger_test.go`) |
| **IP-G9** Fail-closed preservation engine | Every malformed/unknown/contradictory/ambiguous scenario yields explicit failure, no silent action (IRT-3, IRT-26..IRT-30) |

## 4. Execution-time conformance corrections (disclosed)

Two defects were found *by the acceptance battery itself* and fixed at the model root; both are recorded because the Authority should see exactly what changed and why:

1. **De-escalation guard vs Class F taxonomy floor (IRT-14).** The initial `Apply` guard denied the doctrine-lawful T6 descent of a Class F PL-1 temporary to PL-0. IPD-D3 §3 is explicit ("PL-0 on window expiry; PL-2 only by T1/T2 override"), so the fix narrowed the guard with a scoped carve-out (winner T6 ∧ class F ∧ current PL-1 ∧ target PL-0) — doctrine was right, implementation was narrower than doctrine. No test was weakened; the test exposed an implementation defect.
2. **Terminality surface gap (IRT-15).** `Restore` and the DR-6/DR-7 readiness probes initially consulted only the catalogue lifecycle, missing registry-posture terminality (DEL-4 tombstone binding). `Restore` now denies on both surfaces, and the readiness probes gate on a `terminalChain` check covering both. Terminality is now enforced whichever surface discloses it.

Neither correction amends doctrine, semantics or any accepted determination; both strengthen conformance to accepted doctrine.

## 5. Architectural boundary review

- **No AG-4 violations:** no listeners, sockets, endpoints, transport instantiation or trust enforcement anywhere in the package (IRT-17/IRT-18 prove the import surface; the code is library-only).
- **No non-goal breaches:** no encryption, key stores, secrets management, authentication, authorisation, federation, mesh routing or distributed-registry runtime (IR-D9 §2.6).
- **Doctrine unamended:** Registry Resolve, Current Truth, Relationship Stewardship, Discovery, Tension and Trust/WS-I ownership all consumed unamended; Discovery Influence remains NOT ESTABLISHED; Tension remains advisory-only.
- **P5-D/P5-R boundary:** service contracts and trust seams referenced by identity only; no realisation beyond the preservation scope of this commission.

## 6. Determination

The executor's self-assessment is: **IRT-1..IRT-32 PASS · IP-G1..IP-G9 DISCHARGED** · architectural constraints preserved · two disclosed execution-time conformance corrections, both grounded in accepted doctrine. The commission is complete within scope. Final acceptance authority remains with the Authority; this report is evidence, not acceptance.
