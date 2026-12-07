# E8-R-D3 — Explanation & Verification Review (Sections E, F)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections E/F, §4 checklists D5/D6 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour · **Review areas:** Section E — Discovery Explanation Model (WS-E-8-D5); Section F — Discovery Verification Report (WS-E-8-D6)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryNomination.Explanation`, explanation floor in `discoveryViolations`, `VerifyDiscovery`, `ReadinessDiscovery`) + `candidate.go` verbatim carriage; packs WS-E-8-D5, WS-E-8-D6; test battery 35/35 PASS (fresh run 2026-12-07)

---

## 1. Section E — Discovery Explanation Model (WS-E-8-D5): checklist

- **Explanation mandatory? — YES.** Every discovery nomination carries a mandatory, non-empty, human-readable `Explanation` — the answer to "Why was this discovered?" (commission §6). A whitespace-only explanation refuses at production (`WS-E8-X1`) before any candidacy is recorded (`TestWSER8GuardExplanationRequired`, PASS — zero candidates; nothing recorded on refusal).
- **Explanation replayable? — YES.** The explanation is carried verbatim at production and reproduced verbatim at replay (`TestRATE8G7ExplanationReconstructsRationale`, PASS; `TestRATE8I5CandidateExplanation`, PASS — rationale reconstructable from proposal → record → replay).
- **Explanation auditable? — YES.** The rationale of record is carried in the recorded candidate and re-verified by the per-candidate audit conformance pass (`discoveryFindings` re-checks the explanation floor `WS-E8-X1` on every recorded nomination; a lawful estate audits clean — `TestRATE8G6AuditReconstructsCandidate`, PASS; `TestRATE8I4AuditCandidate`, PASS).
- **Explanation immutable? — YES.** The explanation binds the replay identity: `deriveDiscoveryDigest` covers `discovery-explanation` (plus category, basis and every evidence item), so any post-hoc alteration changes the digest and refuses as fabrication (`WS-E8-R1`; stripped explanation refuses `WS-E8-X1` — `TestRATE8F6ReplayFabricatesDiscovery`, PASS). The rationale cannot be silently rewritten by the runtime, the handler, or a later replay.
- **Explanation attributable? — YES.** The explanation is handler-supplied context that never influences the candidate identity (RC-1 — `TestWSER8GuardDigestStamping`, PASS, asserts digest independence), while remaining digest-bound to the nomination content: attribution and rationale are independently derivable and jointly immutable.

Required evidence: `TestRATE8G7ExplanationReconstructsRationale` (PASS), `TestRATE8I5CandidateExplanation` (PASS), `TestWSER8GuardExplanationRequired` (PASS), `TestRATE8F6ReplayFabricatesDiscovery` (PASS). All present, all executable.

## 2. Section F — Discovery Verification Report (WS-E-8-D6): checklist

- **Gates A–E operational? — YES.** `ReadinessDiscovery(rt)` derives the five gates from the verification findings; a gate is NOT-READY only when a blocking defect finding bears on its rules of record. Gate names of record: A Discovery Evidence (`WS-E8-E1` + explanation floor), B Discovery Candidate Production (`WS-E8-T1`, `WS-E8-P1`), C Governance Intake (`RC-3`), D Replay (`WS-E3-R1`, `RL-1`, `WS-E8-T1`, `WS-E8-R1`, `WS-E8-E1` — Gate D includes `WS-E8-R1` so replay-identity forgery is a readiness blocker), E Governance Separation (`RC-3`, `RC-4`, `WS-E8-T1`, `WS-E8-P1`). All five READY over the lawful estate (`TestWSER8ReadinessGates`, PASS).
- **Automatic-failure posture verified? — YES.** Each commissioned automatic failure condition (commission §15) is structurally excluded: knowledge/assertion creation refused at production and at the ledger (Review-only kind allow-list; closed two-value lifecycle beyond intake — `TestRATE8F3CandidateSelfPromotes`, `TestRATE8F4DiscoveryBecomesAssertion`, `TestRATE8F5GovernanceMetadataInjected`, `TestRATE8I6EvolutionConsumptionBoundary`, all PASS); governance decisions never created (intake records the handoff with disposition `Recorded` and no decision — `TestRATE8G8GovernanceIntakeProduced`, `TestRATE8I2CandidateGovernanceIntake`, PASS); lineage/evidence never lost (RL-1 at dispatch, production and ledger; evidence floors at production and replay — F1/F2/F6, PASS); discovery without rationale refused (`WS-E8-X1`, PASS); replay fabrication refused (F6 full battery, PASS).
- **Traceability complete? — YES.** AC-E8-1..15 each map to an executable test and implementation surface (WS-E-8-D6 §3, full 15-row table; reproduced with review determinations in E8-R-D6 §2 — no criterion skipped).
- **Validation complete? — YES.** Fresh runs 2026-12-07: WS-E-8 battery 35/35 (26 RAT + 9 guards), zero failures, zero skips; full behaviour battery 212 PASS / 0 FAIL / 0 SKIP (prior batteries intact — WS-E-3 25, WS-E-4 29, WS-E-5 27, WS-E-6 45, WS-E-7 34); `go test ./...` 43 packages ok; `gofmt -l internal/stimulus` clean; `go vet` clean; `go build ./...` ok.
- **Capability-map treatment complete? — YES.** The WS-E-5 capability-map observations were consumed without scope inflation (WS-E-8-D6 §5): CP-1 (Retention & Replay Conformance Surveillance) and CP-2 (Escalation & Dead-Letter) remain served by the existing F-5/F-8 estate and are not re-implemented here; CP-3/CP-4 (Family & Contract / Suppression lifecycles) remain future workstream scope. Discovery adds only its commissioned observation surface — the treatment is documented for the Authority's determination (VR-5 posture in E8-R-D5 §2).

Required evidence: `TestWSER8ReadinessGates` (PASS), the full WS-E-8 battery (35/35 PASS) and behaviour battery (212 PASS / 0 FAIL / 0 SKIP, fresh run 2026-12-07). All present, all executable.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| — | No defect of any commissioned class identified in Sections E or F | — |

**No DISCOVERY, REPLAY, AUDIT, GOVERNANCE, CONFORMANCE or DOCUMENTATION DEFECT identified in Sections E, F.** Every checklist item is evidenced by the named tests, all PASS.

*End of E8-R-D3.*
