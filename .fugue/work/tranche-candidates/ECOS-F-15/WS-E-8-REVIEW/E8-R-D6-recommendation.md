# E8-R-D6 — Findings Register & Authority Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6 acceptance criteria, §7 gates, §8 automatic failure, §9 findings classification, §10 evidence requirements, §11 decision thresholds, §12 authority intent -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition

---

## 1. Findings register (act §9 — every finding exactly one class)

| # | Finding | Class |
|---|---|---|
| F-1 | Discovery replay has **no lawful-expansion carve-out** (deliberate divergence from the WS-E-5 posture): the digest binds the full nomination content, so any post-recording content change — even the addition of lawful evidence — refuses at replay. Discovery evidence is a discovery of record, not an accumulating posture; the posture note of record is WS-E-8-D3 §3/§5, and the review determination (VR-2) is that this is the correct, conservative replay posture | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-2 | Nomination carriage: the adopted F-7 Discovery Family prohibits Candidate outcomes (doctrine of record), so discovery candidacy rides F-2/F-4 via nomination carriage — the WS-E-4/WS-E-5 precedent, both accepted by disposition. The posture is declared as the first scope disclosure of every `VerifyDiscovery` report; the registry amendment remains the Authority's act alone (VR-1) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-3 | Gates A–E are executor structuring of the commission's letterless §16 acceptance gate into five executable readiness gates — disclosed in WS-E-8-D6 §2 and asserted READY by `TestWSER8ReadinessGates` (mirrors the accepted WS-E-6/WS-E-7 gate posture; Gate D includes `WS-E8-R1` so replay-identity forgery is a readiness blocker) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-4 | In-memory `MemoryCandidateLedger` provider carried from the WS-E-2 provider split (WS-E-2 review F-4 precedent); store-backed providers implement the same interface in later milestones | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-5 | Serial deterministic posture carried forward from the WS-E-2 review F-2 disclosure; discovery replayability and auditability remain strengthened by the posture | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-6 | Evidence polarity is handler-observed and recorded verbatim: conflicting indicators are never resolved by the runtime and sparse evidence is disclosed, never corrected (DI-5 doctrine posture; D1/D2 disclose as declared audit disclosures) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-7 | Already-discovered collapse is canonical-subject-set based: a different trigger over the same canonical subject set in the same category collapses onto the existing candidacy (`CandidateSuppressed`, RET-3 Historical, citing the existing candidacy — never silent); the collapse key is the category-of-record + canonical subject set, disclosed in WS-E-8-D2 §6 | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-8 | CP-1..CP-4 capability-map observations are consumed without scope inflation: CP-1/CP-2 remain served by the existing F-5/F-8 estate, CP-3/CP-4 remain future workstream scope — treatment documented in WS-E-8-D6 §5 (commission §14 requires documented treatment, not re-implementation) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-9 | Digest stamping replaces any handler-supplied digest at production (runtime-stamped replay identity, RC-1): the handler cannot choose its own replay identity, and the digest never influences the candidate identity (`TestWSER8GuardDigestStamping`, PASS) | DISCLOSED ACCEPTABLE DIFFERENCE |
| F-10 | Standing gofmt disclosure: two pre-existing formatting offenders outside the WS-E-8 scope (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`), untouched by this workstream; `gofmt -l internal/stimulus` is clean | DISCLOSED ACCEPTABLE DIFFERENCE |

**Zero defects of any commissioned class** (act §9): no DISCOVERY DEFECT, REPLAY DEFECT, AUDIT DEFECT, GOVERNANCE DEFECT, CONFORMANCE DEFECT or DOCUMENTATION DEFECT was identified anywhere in the estate.

## 2. Acceptance criteria (act §6 — AC-E8-1..15, none skipped)

Every criterion cites its executable test, implementation surface, and replay/audit evidence (act §10 — narrative alone is insufficient). Determinations mirror the WS-E-8-D6 §3 traceability table with the review's independent confirmation.

| Criterion | Test evidence | Surface + replay/audit evidence | Determination |
|---|---|---|---|
| AC-E8-1 Discovery classification operational | `TestWSER8DiscoveryModel` | `discoveryDeterminations`, `DiscoveryCatalogue` (discovery.go); catalogue carried in every audit/verification report (G6) | SATISFIED |
| AC-E8-2 Discovery candidate generation operational | `TestRATE8G1`–`G4`, `TestWSER8GuardSingleNominationPerProposal` | `produceCandidates`, `validateDiscoveryNomination`, `commissionedDiscoveryCategory`; production refusals record nothing (F1) | SATISFIED |
| AC-E8-3 Discovery lineage complete | `TestRATE8G1`, `TestRATE8F2`, `TestRATE8I1` | `ReviewCandidate` RL-1 fields; ledger refuses lineage-free record (RL-1 ET-1) | SATISFIED |
| AC-E8-4 Discovery attribution complete | `TestRATE8I1`, `TestRATE8F5` | HR-5 carriage on `CandidateProposal`/`ReviewCandidate`; governance-metadata carriage refused (RC-4) | SATISFIED |
| AC-E8-5 Discovery replay complete | `TestRATE8G5`, `TestRATE8D3`, `TestRATE8I3`, `TestWSER8GuardDigestStamping` | `ReplayCandidate` re-derivation; DeepEqual reconstruction, independently owned evidence slices | SATISFIED |
| AC-E8-6 Discovery audit complete | `TestRATE8G6`, `TestRATE8I4`, `TestRATE8D1`, `TestRATE8D2` | `AuditDiscovery`, `discoveryFindings`, `discoveryDriftFindings`; disclosures disjoint from defects | SATISFIED |
| AC-E8-7 Discovery explanation operational | `TestRATE8G7`, `TestRATE8I5`, `TestWSER8GuardExplanationRequired` | `WS-E8-X1` floor at production and replay; digest-bound verbatim rationale | SATISFIED |
| AC-E8-8 Discovery categories complete | `TestWSER8DiscoveryModel`, `TestRATE8I7` | `discoveryCategorySpecs` closed over DC-1..DC-6; DC-5/DC-6 NotPermitted of record | SATISFIED |
| AC-E8-9 No knowledge creation exists | `TestRATE8F3`, `TestRATE8F4`, `TestRATE8I6` | Review-only kind allow-list (RC-4); closed two-value lifecycle beyond intake (RC-3) | SATISFIED |
| AC-E8-10 No governance bypass exists | `TestRATE8F5`, `TestWSER8GuardUnknownCategoryRefused`, `TestWSER8DriftRoutingReauthorisationRefused` | Production/refusal gates; doctrine-derived determinations; registry amendment external | SATISFIED |
| AC-E8-11 RL-1 preserved | `TestRATE8F2`, `TestRATE8G1` | RL-1 enforced at dispatch, production and ledger; nothing recorded on refusal | SATISFIED |
| AC-E8-12 RL-2 preserved | `TestRATE8I1`, `TestRATE8D5` | RET-4 Authoritative for F-4 candidacy; suppression at RET-3 Historical; no retention dimension weakened (212/0/0 battery) | SATISFIED |
| AC-E8-13 Discovery candidates governance-bound | `TestRATE8I2`, `TestRATE8I6`, `TestWSER8DriftPermissionUndershootRefused` | RC-3 intake model — disposition `Recorded`, no decision; ledger refuses beyond intake | SATISFIED |
| AC-E8-14 Replay reconstructs rationale | `TestRATE8G7`, `TestRATE8I5`, `TestRATE8F6` | Digest-bound explanation; verbatim proposal → record → replay; stripped rationale refuses | SATISFIED |
| AC-E8-15 Discovery subordinate to governance | `TestRATE8I6`, `TestRATE8I7`, `TestWSER8DriftRoutingReauthorisationRefused`, `TestWSER8ReadinessGates` | RC-3/RC-4 structural exclusions; Gate E READY; doctrine-derived determinations | SATISFIED |

**AC-E8-1..15: ALL SATISFIED. No criterion skipped.**

## 3. Gates (act §7)

| Gate | Name | Determination | Evidence |
|---|---|---|---|
| A | Discovery Evidence | **PASS** | `TestRATE8F1DiscoveryWithoutEvidence`, `TestWSER8GuardNoSelfAuthorisingSource`, `TestWSER8GuardExplanationRequired` — floors enforced, nothing recorded on refusal; Gate A READY |
| B | Discovery Candidate Production | **PASS** | `TestRATE8G1`–`G4`, `TestWSER8GuardUnknownCategoryRefused`, `TestRATE8I7ReplayDiscoveryCrossFamily` — production gate lawful over the closed vocabulary; Gate B READY |
| C | Governance Intake | **PASS** | `TestRATE8G8GovernanceIntakeProduced`, `TestRATE8I2CandidateGovernanceIntake` — intake identity derives (RC-3), disposition `Recorded`, no decision; Gate C READY |
| D | Replay | **PASS** | `TestRATE8G5`, `TestRATE8D3`, `TestRATE8F6ReplayFabricatesDiscovery`, `TestWSER8GuardDigestStamping` — re-derivation everywhere, fabrication refused by name; Gate D includes `WS-E8-R1` (forged identity blocks readiness); Gate D READY |
| E | Governance Separation | **PASS** | `TestRATE8I6`, `TestRATE8F3`–`F5`, both drift tests — structural exclusions hold; Gate E READY |

All gates demonstrated through `TestWSER8ReadinessGates` (PASS) and the per-gate refusal tests above.

## 4. Automatic failure review (act §8)

The review explicitly verified that none of the following occurred:

| Condition | Determination | Evidence |
|---|---|---|
| Knowledge created | Did not occur | Review-only kind allow-list; closed lifecycle (F3/F4/I6) |
| Assertion created | Did not occur | Assertion metadata refused; asserted states refused (F4) |
| Governance decision created | Did not occur | Intake disposition `Recorded`, no decision (G8/I2) |
| Lineage lost | Did not occur | RL-1 at dispatch/production/ledger; nothing recorded on refusal (F2/G1) |
| Evidence lost | Did not occur | Evidence floors at production and replay (F1/F6); verbatim carriage (G1) |
| Discovery without rationale | Did not occur | `WS-E8-X1` floor at production and replay (GuardExplanationRequired/F6) |
| Replay fabrication | Did not occur | Full fabrication battery refused by name (F6; GuardDigestStamping) |

**No automatic failure condition occurred.**

## 5. Decision thresholds (act §11)

| Threshold requirement | Determination |
|---|---|
| AC-E8-1..15 ALL SATISFIED | met — §2 above, no criterion skipped |
| All Gates PASS | met — §3 above, each with evidence |
| Golden 100% PASS | met — G1..G8, 8/8 (fresh run) |
| Dark 100% PASS | met — D1..D5, 5/5 (fresh run) |
| Failure 100% PASS | met — F1..F6, 6/6 (fresh run) |
| Integration 100% PASS | met — I1..I7, 7/7 (fresh run) |
| Zero defects of any commissioned class | met — §1 above |

REJECT conditions (§11): none triggered — no knowledge created, no governance bypass, discovery fully traceable (lineage + attribution + rationale of record), replay reconstructs every discovery (G5/D3/F6), no fabrication accepted (digest/lineage/identity re-derivation everywhere). RETURN FOR AMENDMENT conditions: none triggered — discovery rationale is mandatory, digest-bound and reconstructable (VR-3), the category model is complete and closed (§1/E8-R-D4), traceability is complete (§2), and the replay posture is defined and explicit (VR-2; WS-E-8-D3 §3/§5).

## 6. Authority recommendation

**RECOMMENDATION: PASS**

The WS-E-8 estate answers the Authority's questions (act §12) — *what was discovered? why was it discovered? can the rationale replay? can the rationale audit? can governance challenge it?* — through executable evidence:

- **Discovered, and explainable**: every discovery carries a mandatory, digest-bound, human-readable rationale carried verbatim from proposal to record to replay (G7/I5) — the runtime cannot notice without saying why.
- **Replayable**: replay re-derives the candidate from its recorded lineage (trigger digest, candidate identity, intake identity, governance disposition), reproducing a DeepEqual equivalent reconstruction with independently owned evidence (G5/D3) — and refuses fabrication in every attempted class (F6).
- **Auditable**: `AuditDiscovery` composes per-candidate conformance, doctrine drift and the catalogue of record in deterministic order, disclosing sparse evidence and unresolved conflicts while defecting violations (G6/I4/D1/D2).
- **Challengeable by governance**: the rationale of record is immutable — governance reads exactly what the handler recorded and any post-hoc alteration is a detectable fabrication refusal; challenge flows through the intake, never through mutation.
- **Governance-bound**: discovery terminates at candidacy (RC-3/RC-4 structural exclusions), doctrine determinations are computed from the adopted registry with drift refused as architecture defects, and Gate E holds — the runtime may discover and propose, it may never conclude (commission §2; DI-4/DI-5/DI-6).

And the doctrine of record holds end to end: **Discovery → Candidate, never Discovery → Knowledge** — every discovery remains replayable, attributable, auditable, explainable and governance-bound (commission §16).

Fresh validation 2026-12-07: `gofmt -l internal/stimulus` clean; `go vet ./internal/stimulus/behaviour/` clean; `go build ./...` ok; `go test ./...` 43 packages ok; behaviour battery 212 PASS / 0 FAIL / 0 SKIP; WS-E-8 battery 35/35 (26 RAT + 9 guards); prior batteries intact (WS-E-3 25, WS-E-4 29, WS-E-5 27, WS-E-6 45, WS-E-7 34).

The recommendation is recorded only — the disposition remains the Authority's alone.

*End of E8-R-D6.*
