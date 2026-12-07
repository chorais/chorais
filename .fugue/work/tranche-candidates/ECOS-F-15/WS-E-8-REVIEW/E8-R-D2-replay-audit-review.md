# E8-R-D2 — Replay & Audit Review (Sections C, D)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections C/D, §4 checklists D3/D4 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour · **Review areas:** Section C — Discovery Replay Model (WS-E-8-D3); Section D — Discovery Audit Report (WS-E-8-D4)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` discovery fabrication checks) + `discovery.go` (`discoveryDigestViolation`, `discoveryViolations`, `AuditDiscovery`, `discoveryFindings`, `discoveryDriftFindings`); packs WS-E-8-D3, WS-E-8-D4; test battery 35/35 PASS (fresh run 2026-12-07)

---

## 1. Section C — Discovery Replay Model (WS-E-8-D3): checklist

- **Replay re-derives? — YES.** `ReplayCandidate` re-derives a recorded discovery candidate from its own recorded lineage exactly as in WS-E-3: the trigger digest, candidate identity, intake identity and governance-intake disposition are all recomputed and any mismatch refuses. The replayed copy is an equivalent reconstruction with independently owned slices (`cloneDiscoveryNomination` deep-copies the evidence collection) — recorded and replayed candidates never alias handler state (`TestRATE8G5ReplayReproducesCandidate`, PASS — DeepEqual, independent evidence slice).
- **Replay refuses fabrication? — YES.** After the WS-E-3/WS-E-4/WS-E-5 checks, the discovery fabrication battery runs in deterministic order — category of record (`WS-E8-T1`/`WS-E8-P1`/basis mismatch), evidence floor (`WS-E8-E1`, including self-sourced evidence), explanation floor (`WS-E8-X1`), replay identity (`WS-E8-R1`) — and every refusal is a typed ET-1 naming the rule of record (`TestRATE8F6ReplayFabricatesDiscovery`, PASS: unknown category `DC-9` → `WS-E8-T1`; synthetic lineage-consistent DC-5 with correct digest → `WS-E8-P1`; stripped evidence → `WS-E8-E1`; self-sourced evidence → `WS-E8-E1`; stripped explanation → `WS-E8-X1`; empty digest → `WS-E8-R1`; tampered digest → `WS-E8-R1`). No refusal silently repairs, expands or re-authorises the nomination.
- **Replay identity re-derives? — YES.** `discoveryDigestViolation` recomputes the digest from the recorded nomination content at every replay; an empty or non-re-deriving digest refuses `WS-E8-R1` (F6, PASS). The stamped nomination replays (`TestWSER8GuardDigestStamping`, PASS) — identity is derived, never asserted.
- **Replay explanation preserved? — YES.** The explanation is carried verbatim at production and reproduced verbatim at replay (`TestRATE8G7ExplanationReconstructsRationale`, PASS; `TestRATE8I5CandidateExplanation`, PASS — proposal → record → replay); a nomination stripped of its explanation refuses as fabrication (F6, PASS).
- **Discovery digest enforced? — YES.** The digest binds the full nomination content, so any post-recording content change — even the addition of lawful evidence — breaks the replay identity and refuses (WS-E-8-D3 §3). Recorded-nomination content is immutable at replay.
- **Lawful-expansion posture explicit? — YES.** The posture is explicit by deliberate absence: discovery nominations have **no lawful-expansion carve-out**, unlike WS-E-5. The posture note of record (WS-E-8-D3 §3, §5) records why — discovery evidence is a discovery of record, not an accumulating posture, and expansion is governance's act, not the runtime's. The WS-E-5 review recorded "lawful expansion" as an implementation behaviour rather than architecture; WS-E-8 deliberately does not inherit it, which is the conservative direction and satisfies DI-2 without expansion semantics (VR-2 determination in E8-R-D5 §2; recorded below as finding F-1, DISCLOSED ACCEPTABLE DIFFERENCE).

Required evidence: `TestRATE8G5ReplayReproducesCandidate` (PASS), `TestRATE8D3HistoricalReplay` (PASS — replay after later ledger activity reproduces the historical candidate exactly), `TestRATE8F6ReplayFabricatesDiscovery` (PASS), `TestWSER8GuardDigestStamping` (PASS). All present, all executable.

## 2. Section D — Discovery Audit Report (WS-E-8-D4): checklist

- **Per-candidate audit operational? — YES.** `AuditDiscovery(rt)` composes, in deterministic order over the candidate ledger's append order: per-candidate discovery conformance (`discoveryFindings` — every recorded nomination re-checked against the discovery model of record), doctrine drift (`discoveryDriftFindings`), and the full six-category catalogue of record. A lawful estate audits with zero defects and the catalogue carried (`TestRATE8G6AuditReconstructsCandidate`, PASS — 1 candidate, 0 defects, 6 categories, ≥3 verification disclosures; `TestRATE8I4AuditCandidate`, PASS — DC-4 candidate audits clean). Nil nominations produce no findings — plain WS-E-3 candidacy remains outside the discovery estate.
- **Drift detection operational? — YES.** The runtime registry is compared against the doctrine determinations for every permitted category basis: routing re-authorisation (`WS-E8-T1`) and permission undershoot (`WS-E8-P1`) surface as verification architecture defects (`TestWSER8DriftRoutingReauthorisationRefused`, PASS — defect on subject `DC-1`; `TestWSER8DriftPermissionUndershootRefused`, PASS — blocking).
- **Sparse-evidence disclosures visible? — YES.** A single-item evidence collection is recorded as a declared disclosure ("sparse discovery evidence", `WS-E8-E1`), never a defect (`TestRATE8D1SparseEvidence`, PASS — 1 candidate produced lawfully, zero audit defects, disclosure recorded verbatim and unresolved).
- **Conflicting indicators disclosed? — YES.** 1 supporting + 1 conflicting evidence item is recorded verbatim and unresolved — a declared disclosure ("conflicting discovery indicators… unresolved", `WS-E8-A1`), never resolved by the runtime (`TestRATE8D2ConflictingIndicators`, PASS — the candidacy itself replays; DI-5 held).
- **Finding classification complete? — YES.** Every audit finding carries exactly one kind: `KindConformanceDefect` (doctrine/digest violations — blocking), `KindArchitectureDefect` (registry drift — blocking), or `KindDisclosed` (sparse evidence, conflicting indicators, verification scope disclosures — non-blocking). No ambiguous classification exists; `Defects()` and `Disclosures()` are disjoint views of the same deterministic findings.

Required evidence: `TestRATE8G6AuditReconstructsCandidate` (PASS), `TestRATE8I4AuditCandidate` (PASS), `TestRATE8D1SparseEvidence` (PASS), `TestRATE8D2ConflictingIndicators` (PASS), `TestWSER8DriftRoutingReauthorisationRefused` (PASS), `TestWSER8DriftPermissionUndershootRefused` (PASS). All present, all executable.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| F-1 | Discovery replay has **no lawful-expansion carve-out** (deliberate divergence from the WS-E-5 posture): the digest binds the full nomination content, so any post-recording content change — even the addition of lawful evidence — refuses at replay. The posture note of record is WS-E-8-D3 §3/§5; the review determination (VR-2, E8-R-D5 §2) is that this is the **correct, conservative** replay posture for discovery, since discovery evidence is a discovery of record rather than an accumulating posture | DISCLOSED ACCEPTABLE DIFFERENCE |
| — | No defect of any commissioned class identified in Sections C or D | — |

**No REPLAY, AUDIT, DISCOVERY, GOVERNANCE, CONFORMANCE or DOCUMENTATION DEFECT identified in Sections C, D.** Every checklist item is evidenced by the named tests, all PASS.

*End of E8-R-D2.*
