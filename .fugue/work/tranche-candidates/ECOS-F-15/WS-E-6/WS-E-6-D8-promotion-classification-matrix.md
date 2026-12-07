# WS-E6-D8 — Promotion Classification Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §7–§9, §11 deliverable D2 (Promotion Policy Matrix); ADDENDUM-01 §5–§9 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3 RC-3/RC-4 (candidate ≠ governance-approved, never asserts); RETENTION-DISPOSITION-01 §5 (RL-1) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`PromotionClassificationMatrix`, `PromotionRow`, `promotionClassificationFor`, `checkPromotionGate`, `preDeclaredExecutionPolicies`)
- **Architectural basis:** ADDENDUM-01 §6 — default rule: every candidate class is PP-C Human Review Required until justification is provided; no candidate class may begin as PP-A by default; §7 — no row may be left blank

---

## 1. The matrix of record

`PromotionClassificationMatrix()` returns one row per candidate type of record (derived from the D1 matrix, so the two can never drift); **no row is blank**:

| Candidate Type | PP-A | PP-B | PP-C | Justification |
|---|---|---|---|---|
| `Review` (WS-E-3) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); the runtime records the governance decision and realises it, never promotes by itself |
| `Re-Evaluation` (WS-E-4) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); challenge propositions never promote themselves |
| `Maturity` (WS-E-5) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); the runtime concluded a might, governance alone concludes a has, and its execution is recorded — never self-advanced |
| `Compensation` (WS-E-6) | ✗ | ✗ | **PP-C Human Review Required** | default safety rule (ADDENDUM-01 §6); a compensation candidate counteracts a previous action only under its own governance decision |

No justification for PP-A or PP-B exists in the WS-E-6 estate: the automatic-promotion safeguards (APS-1..5, ADDENDUM-01 §8) have not been positively argued for any candidate class, so the default rule holds everywhere.

## 2. The classification is doctrine-sourced, never self-authorised

`promotionClassificationFor(candidateType)` is a lookup into the doctrine matrix of record — the runtime has no configuration path by which a promotion classification can be widened (WS-E5 posture VR-4 preserved). The classification is enforced twice: at execution (`checkPromotionGate`) and again at replay (`ReplayExecution` promotion-class vs doctrine matrix).

## 3. The promotion gate of record (`checkPromotionGate`)

- **PP-A refused outright** — automatic promotion without verified APS-1..5 safeguards is refused (RAT-E6-F4; `TestRATE6F4AutomaticPromotionWithoutSafeguards`, PASS). This is structurally unreachable while the matrix classifies everything PP-C, and guard-tested so a future doctrine change cannot silently open an automatic path.
- **PP-B lawful withholding** — PP-B proceeds only when a pre-declared execution policy of record exists; `preDeclaredExecutionPolicies()` declares none, so a managed classification lawfully withholds execution — the decision is retained, execution absent, with a withholding detail of record (RAT-E6-D5; `TestRATE6D5PolicyManagedExecutionUnavailable`, PASS). The mechanism is implemented and guard-tested, and remains unavailable until an Authority-authorised pre-declared policy exists.
- **PP-C proceeds** — the recorded accepted decision with provenance **is** the governance review and approval (ADDENDUM-01 §6): Human Review does not mean no execution; it means no execution without a recorded governance act.

## 4. Evidence of record

- `TestRATE6G7PromotionClassificationMatrixComplete` — matrix complete, no blank rows, every classification PP-C, justifications present (PASS).
- `TestWSER6PromotionDefaultSafetyRule` — default safety rule holds for every type of record; doctrine matrix is sole source (PASS).
- `TestRATE6F4`, `TestRATE6D5` — gate behaviour executable (PASS).
- Replay floor: promotion-vs-doctrine mismatch refuses at `ReplayExecution` (WS-E6-R1; `TestRATE6F11ReplayAcceptsDivergentExecutionIdentity` posture).

*End of WS-E6-D8.*
