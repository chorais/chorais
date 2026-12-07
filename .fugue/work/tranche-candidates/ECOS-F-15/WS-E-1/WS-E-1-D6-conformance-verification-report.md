# WS-E-1-D6 — Conformance Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 (COMMISSIONED) §4, deliverable D6 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 ADDENDUM-01 §§2–4 -->
<!-- Implementation executor session; no authority act is created by this pack.
     WS-E-1 acceptance (COMPLETE · ACCEPTED) is an Authority act and is NOT
     granted by this report. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Milestone:** WS-E-1 Signal Family Contracts
- **Status:** CANDIDATE — all executed verification passes; no unresolved defects
- **Verification surface:** `lattice/internal/stimulus/family/verify.go` (`Verify`, deterministic findings) · `family_test.go` (RAT-E1 suite)
- **Test evidence:** `go test ./internal/stimulus/family/` — 15/15 PASS (G1..G5, D1..D4, F1..F5, determinism); `go build ./...` and `go test ./...` (full module) green — no regressions to WS-B-4 (`internal/stimulus` 11/11 PASS, untouched)

---

## 1. Governance verification

- [x] **Outcome matrices valid** — all eight families declare closed Permitted/Prohibited spaces over the four adopted classes; Required ⊆ Permitted; Permitted ∩ Prohibited = ∅ (`validateFamily`, RAT-E1-G2).
- [x] **No illegal family outcomes** — handler outcome classes conform to every served family's matrix; the illegal path is proven refused (RAT-E1-F1, ET-1 AC-E1-1).
- [x] **Closure invariant verified** — every outcome class is Permitted or Prohibited per family; an unclosed space is refused at registration (RAT-E1-G1 proves the CLOSURE defect fires) and reported by `Verify`.

**Findings:** none.

## 2. Replay verification

- [x] **Replay guarantees valid** — every family's (guarantee, retention, mechanism) triple passes `CheckFloor` (RAT-E1-G4); capability model enforces AUTHORITATIVE = RET-4 + Persisted alone (RT-4 strict superset, ADOPTION-01 §5).
- [x] **No guarantee undershoot** — handler `ReplayRequirement` floor check for durable contracts (RAT-E1-F2 refusal at handler level and family level, ET-1 RL-2); deployment-policy undershoot is a Conformance Failure by construction of the check.
- [x] **RL-2 validated** — floor semantics proven in both directions (derivation satisfies HISTORICAL from RET-2 — RAT-E1-D2; direct persistence from RET-2 does not — RAT-E1-G4 refusal).

**Findings:** none.

## 3. Retention verification

- [x] **RT classes valid** — RET-1..RET-4 closed set; unknown classes refused (ET-1 AC-E1-2).
- [x] **Durable witness rule validated** — durable contracts must embed RL-1 minimum identifiers `[SignalID, EventID, Subjects, Source]`; the deficient path is proven refused (RAT-E1-F3, ET-1 RL-1).
- [x] **RL-1 validated** — per-outcome overrides never fall below the outcome's durable floor; Candidate/Governed outcomes always RET-4 under ambiguity (RAT-E1-G3, RAT-E1-D4).

**Findings:**

| # | Classification | Detail |
|---|---|---|
| RT-1 | DISCLOSED ACCEPTABLE DIFFERENCE | F-1 evidence materialisations (RET-3) are retained by the emitting evidence contract, outside the WS-E-1 family retention declaration. The family declares RET-2 for its own outcomes with a SUMMARY/Aggregate guarantee; the materialisation case is recorded in `ReplayDetail` for the D3 reconciliation. No code invalidated. |
| RT-2 | DISCLOSED ACCEPTABLE DIFFERENCE | F-3 declares no code-level signal type labels (ST-9 machinery is SIF-9-1..6-typed). Family contracts are declared without type routing per commission §2 (contracts only); declared in `Family.Disclosures`, honoured by verification (family served by contract-only fixtures, D5). |

## 4. Handlers verification

- [x] **Every handler classified** — all 14 production contracts declare exactly one `HandlerClass`; unknown classes refused (ET-1 WS-E-1-D5).
- [x] **Every handler mapped** — every contract serves only registered families; every consumed type routes to a served family; no orphan types (ET-1 AC-E1-5 refusals).
- [x] **Outcome classes legal** — RAT-E1-G5 re-asserts per-contract legality independently of registration refusal.

**Findings:** none.

## 5. Cross-artefact validation (ADDENDUM-01 §3)

**Family → Outcome**
- [x] Every family mapped to a closed outcome space (D2)
- [x] No orphan family — every family F-1..F-8 is served by at least one contract of record (D5 §2); a family without contracts and without a disclosure is reported by `crossArtefactFindings` (DOCUMENTATION_DEFECT, proven firing by the registry-only verification path in the determinism test)
- [x] No orphan outcome class — every Required outcome class is reachable through a registered contract (AC-E1-8, no silent outcome path); Permitted-but-uninhabited classes are legitimate contract space, not defects (WS-E-1 scope: contracts, not behaviour)

**Family → Retention**
- [x] Every family assigned an RT class (D3 §3)
- [x] No undefined retention behaviour — defaults + per-outcome overrides resolve through `RetentionFor` for every class

**Family → Replay**
- [x] Every family assigned a replay guarantee (D4 §4)
- [x] Satisfaction mechanism documented for every family, including the derivation standing case (F-2)

**Handler → Outcome**
- [x] Every handler declares an output class (AC-E1-4)
- [x] Every output class legal for its served families (AC-E1-5)

## 6. Boundary validation (ADDENDUM-01 §4)

**Behaviour boundary**
- [x] Candidate ≠ Governed, Operational ≠ Candidate, Observational ≠ Candidate — enum distinctness checked (`boundaryFindings`, BEHAVIOUR-BOUNDARY)

**Governance boundary**
- [x] Runtime does not govern — F-5 prohibits Candidate + Governed (RAT-E1-G2 assertion)
- [x] Candidates only propose — CandidateProducer semantics; execution stays governance-decided (DP-DA-C)
- [x] Governed outcomes reflect decisions — GovernanceNotifier records, never executes

**Retention boundary**
- [x] Signals remain non-record classes — no SIGNAL record class minted (SIG-2; DP-UE-C)
- [x] Record-class retention unaffected — the package owns no knowledge-plane storage
- [x] No retention rule alters MUT-1..8 — the package holds no mutation path; declarations only, raised never lowered

**Naming boundary** (ADOPTION-01 §9)
- [x] Code-level identifiers use RET-1..RET-4; RT-1..RT-9 Repository Truth untouched; no rename migration performed

## 7. Verification determinism (AC-E1-10)

- [x] `Verify` is deterministic: double-run over the full production set produces byte-identical findings (RAT-E1-ConformanceReportDeterministic, `reflect.DeepEqual`)
- [x] Findings are ordered deterministically (section → kind → subject → rule → detail) and carry rule-level provenance (AC-E1-\*, HR-\*, RL-\*, RAT-E1-\*)
- [x] The production conformance set verifies with **zero defects**; the registry-only path produces only the expected CrossArtefact orphan findings (no contracts supplied)

## 8. Acceptance criteria disposition (AC-E1-1..10)

| AC | Criterion | Evidence | Result |
|---|---|---|---|
| AC-E1-1 | Families declare Permitted/Required/Prohibited | D2; RAT-E1-G1/G2/F1 | PASS |
| AC-E1-2 | Families declare Retention Class | D3; RAT-E1-G3 | PASS |
| AC-E1-3 | Families declare Replay Guarantee | D4; RAT-E1-G4 | PASS |
| AC-E1-4 | Every handler declares Outcome Class | D5; RAT-E1-G5/F4 | PASS |
| AC-E1-5 | Handler outcome classes conform to family matrices | D5 §2; RAT-E1-G5/F1 | PASS |
| AC-E1-6 | Replay guarantees satisfy RL-2 | D4 §5; RAT-E1-G4/F2 | PASS |
| AC-E1-7 | Durable outcomes satisfy RL-1 | D3 §5; RAT-E1-F3 | PASS |
| AC-E1-8 | No silent outcome path | D2 §4; RAT-E1-F5; crossArtefactFindings | PASS |
| AC-E1-9 | No family violates the classification model | D2 §3; RAT-E1-G2/F4; boundaryFindings | PASS |
| AC-E1-10 | Conformance model replayable and auditable | §7; determinism test | PASS |

**Golden tests RAT-E1-G1..G5:** PASS · **Dark tests RAT-E1-D1..D4:** PASS · **Failure tests RAT-E1-F1..F5:** PASS

Every family possesses a complete Outcome Contract (D2), Retention Contract (D3) and Replay Contract (D4) under the adopted behavioural architecture.

## 9. Executor notes for the Authority

1. **Scope discipline held.** Commission §2's exclusions (re-evaluation, maturity, discovery execution, replay execution, governance decisions) were implemented nowhere; handler fixtures bind no-op stubs purely to prove conformance and dispatch delegation.
2. **One design reconciliation worth recording.** A candidate conformance rule ("per-outcome retention overrides may sit below the family default only for Observational outcomes") was **removed** during implementation: it contradicted the adopted F-3 matrix (typed failures RET-3 below the RET-4 default) and F-8 (requests RET-1). The adopted matrices are doctrine of record; the retained model enforces the durable floor (RL-1) plus the explicitly declared ReplayRetention as the guarantee-bearing class. No adopted artefact is contradicted.
3. **Posture.** This report recommends the WS-E-1 gate for consideration: D1–D6 complete, AC-E1-1..10 pass, all Golden/Dark/Failure tests pass. COMPLETE · ACCEPTED remains the Authority's act.

*End of WS-E-1-D6.*
