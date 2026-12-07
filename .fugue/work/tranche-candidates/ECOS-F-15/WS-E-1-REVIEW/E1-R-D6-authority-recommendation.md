# E1-R-D6 — Authority Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5, deliverable D6 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- The PASS / PASS WITH CONDITIONS determination is the Authority's act, not this recommendation. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-1 Signal Family Contracts
- **Scope:** Consolidated recommendation from E1-R-D1..D5 against WS-E-1-REVIEW-01 §2 review questions, §4 acceptance criteria and §7 review outcomes.
- **Ground truth:** `lattice/internal/stimulus/family/` (reviewed estate), WS-E-1-D1..D6 packs, `go test ./internal/stimulus/...` green (15/15 RAT-E1 tests + WS-B-4 stimulus regression).

---

## 1. Recommendation

**RECOMMENDED: PASS WITH CONDITIONS**

WS-E-1 has produced the behavioural equivalent of what WS-B produced for records: a complete, replayable, auditable, retention-aware behaviour contract. The single genuine defect found is a minor registry-hygiene gap whose remediation is carried, by design, into the already-commissioned WS-E-2 registration framework.

## 2. Review questions — consolidated answers

| RQ | Answer |
|---|---|
| E1-RQ-1 Complete family contracts? | Yes — all 8 adopted families (F-1..F-8) carry Purpose, Scope, Ownership, Outcome space, Retention, Replay guarantee + satisfaction mechanism (E1-R-D1 §1, D3 §§1–2) |
| E1-RQ-2 Unambiguous outcome spaces? | Yes — closed, disjoint, Required ⊆ Permitted; requirement semantics explicit via `RequirementNote` (E1-R-D2 §1) |
| E1-RQ-3 Retention class + replay guarantee + satisfaction mechanism declared? | Yes — every family; two-part guarantees bind explicit `ReplayRetention`; derivation route documented for F-2 (E1-R-D3 §§1–2) |
| E1-RQ-4 Every handler validatable against family rules? | Yes — registration-time ET-1 conformance across matrix, routing, lineage, floor and failure declarations (E1-R-D4 §1) |
| E1-RQ-5 RL-1 / RL-2 enforceable? | Yes — both are executable refusals at registration (RAT-E1-F2/F3), with the deployment dimension activating at WS-E-2 (E1-R-D3 §3) |
| E1-RQ-6 Silent outcomes / replay undershoot / lineage loss prevented? | Yes at the contract layer — typed refusals all proven to fire (RAT-E1-F1..F5); runtime-side durable-outcome enforcement is WS-E-2 scope (E1-R-D3 §4) |
| E1-RQ-7 Revised model applied consistently? | Yes — Stimulus → Signal → Handler → Classified Outcome is governing law in code and doctrine; Candidate → Governance → Evolution is a specialised branch, honoured by construction (E1-R-D2 §2) |

## 3. Acceptance criteria

AC-E1-1 through AC-E1-10: **all SATISFIED** (E1-R-D5 §1). No criterion skipped; cross-artefact and boundary validations complete (E1-R-D5 §§2–3).

## 4. Conditions

| # | Condition | Disposition | Blocking? |
|---|---|---|---|
| C-1 | Duplicate handler-contract `Name`s must be refused at registration (E1-R-D4 E-1, CONFORMANCE DEFECT minor) | Implement in WS-E-2 D1 `Runtime.Register` as a deterministic refusal with a dedicated test; the frozen WS-E-1 estate is not retrofitted | Non-blocking for WS-E-1 acceptance; **blocking for WS-E-2 acceptance** |
| C-2 | F-3 type routing remains unrealised until ST-9 machinery emission is commissioned | Tracked as disclosed acceptable difference (E1-R-D1 A-1, E1-R-D4 E-2) | No |

All disclosed differences from WS-E-1-D6 §3 carry forward unchanged: F-3 untyped contracts, F-7 pre-emission telemetry, F-1 materialisation, label vocabulary, RET-FLOOR design reconciliation (per-outcome overrides legal below family default; durable floor + explicit `ReplayRetention` binding).

## 5. WS-B equivalence conclusion (Authority Intent §8)

WS-B produced for structures: closed record vocabulary, typed structural refusals, registration-time conformance, deterministic verification. WS-E-1 produces for behaviour: closed outcome vocabulary (four classes), typed doctrine-named refusals (ET-1 with rule provenance), registration-time contract conformance, deterministic verification, plus the retention and replay dimensions WS-B never needed. The contract layer is complete, self-consistent and safe to build on: WS-E-2 can make these contracts executable without reopening behavioural doctrine.

## 6. Evidence base

- `go test ./internal/stimulus/...` — 15/15 RAT-E1 tests (G1..G5, D1..D4, F1..F5, determinism) plus WS-B-4 stimulus regression, all green at review time.
- Reviewed estate: `lattice/internal/stimulus/family/{family,outcome,retention,replay,handler,verify}.go` + `family_test.go`.
- Doctrine of record: WS-E-1-D1..D6 packs; WS-E-SR-D1..D8 (amended); WS-E-ARCHITECTURE-ADOPTION-01 (AC-D6, RT-D5, RL-1, RL-2); WS-E-RETENTION-DISPOSITION-01.

*End of E1-R-D6.*
