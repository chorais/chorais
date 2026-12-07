# AC-D3 — Signal Family Outcome Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §5 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** `AC-D2` §3 (per-family chain determinations); `WS-E-SR-D1` (families F-1..F-8); `WS-E-SR-D2` (prohibitions); outcome classification per `BR-D2`/AC-D5 §2 (Observational / Operational / Candidate / Governed + the Recording invariant)

---

## 1. Determination (commission §5)

**YES — Signal Families should define Permitted, Required and Prohibited outcomes for all signal types within the family.** This extends the derivation authority established in WS-E-SR-D1 §5 (family → type, handler signature, replay projection, audit class) with a fifth governed dimension: **the outcome space**. The family is the correct unit because it is the doctrine-anchored grouping: each family's permitted outcomes cite the clauses that created the family.

Two cross-cutting invariants apply to every family and are not repeated per row:

- **Recording (R):** every outcome is recorded — no silent termination, no hidden state (HR-1; `DispatchOutcome`; SRP-3).
- **Closure (C):** each family's outcome space is closed; anything not Permitted is Prohibited, and a type outside its family's space is a conformance failure at registration (extends WS-E-1 family-conformance check).

## 2. Family outcome matrix

| Family | Permitted outcomes | Required outcomes | Prohibited outcomes | Grounding |
|---|---|---|---|---|
| **F-1 Usage** | Observational (usage telemetry, evidence vocabulary) | Recording of each emission (R) | Knowledge-plane mutation; operational mutation; governance acts by the signal | IA-05 §11.2; IA-06.13; F5 |
| **F-2 Interpretation** | Observational (carriage telemetry) · Candidate (derived-assertion, dissonance paths) | Lossless carriage preservation (ADDENDUM-05 §7); DP-ID-E attribution | Interpretation by the signal (ST-2 correction); mutation; admissibility feedback | DP-UE-C; SIG-3; DP-ID-E |
| **F-3 Lifecycle** | Exactly the SCR-9-2 closed set: Governed (ECOS-LIFECYCLE record) · Candidate (REVAL request) · Operational (typed failure) | Exactly-one resolution per execution (SCR-9-2) | Anything outside the closed set; silent outcomes | ST-9; SCR-9-2; SIG-4 |
| **F-4 Review** | Candidate (review candidacy — the family's contract) · Observational (recording of the observation itself) | **Candidacy or recorded de-duplication** — a Review signal resolves to a candidate or to a recorded collapse (RET-2), never to unrecorded silence | Governance execution by the handler; decay/promotion/re-eval mutation; local unrecorded termination | ADR-0136 D1; DP-3=B; RET-2 |
| **F-5 Runtime** | Observational (traces, metrics, health, diagnostics) · Operational (typed failure, dead-letter ledger, retries, alerts) | Recording; closed outcome space (delivered / failed / Unrouted) | **Candidacy** (category error — escalate by new stimulus, e.g. F-4, never self-candidacy); knowledge-plane effects; unbounded state | SRP-3/CONC-1; RET-1..4; HM-4 |
| **F-6 Governance** | Observational (act telemetry) · Governed (lifecycle records of executed acts) | Recording with act reference and preserved attribution | Self-candidacy of an executed act; ranking/scoring; mutation | DP-DA-C; ADR-0136 four-family set; IA-05 §11.2 |
| **F-7 Discovery** | **Observational only** | Recording (when the family is activated — Future WS-E) | **Everything else**: candidacy, operational effects, any feedback into admissibility | DP-2=A; DP-V10; ADR-0131 |
| **F-8 Replay** | Observational (RO-1..RO-5 outcome records, audit trails) · Operational (replay orchestration, bounded re-dispatch) | Source discipline (Historical/Replay never conflated); order preservation (RAT-B4-3-15) | **Candidacy and mutation** — replay is side-effect-free on the knowledge plane; discrepancies surface as new stimuli | G-R1..G-R12; ADDENDUM-05 §7; DG-10 |

## 3. Reading the matrix

1. **Permitted ≠ mandatory.** Permitted outcomes are the family's legal space; Required names what each execution must resolve to (most families require only Recording).
2. **F-4 is the sole Required-candidacy family** — this is the precise sense in which the SR chain survives: as the contract of the Review family, not of behaviour in general.
3. **Prohibitions are load-bearing.** F-5/F-7/F-8 prohibit candidacy for distinct doctrinal reasons (category error, admissibility purity, replay side-effect-freedom). Three independent grounds for the same prohibition is strong evidence the prohibition is architectural, not incidental (AC-D2 §3).
4. **Escalation path preserved.** Where an operational or observational outcome reveals something doctrinally reviewable, the escalation is always: **new Stimulus → new Signal** (correct family) — never the original handler self-elevating. This keeps the chain acyclic and keeps every escalation lineage-traceable (DP-DA-F).

## 4. Conformance consequences for WS-E

- Handler registration (WS-E-1) must verify a handler's declared outcome class(es) against its family's matrix — the conformance check gains an outcome-space dimension.
- Any handler needing an outcome outside its family's Permitted set must be reclassified to the family that permits it, or the family must be extended by a reviewable act. Neither is done silently.

## 5. Acceptance contribution

Satisfies commission §5 (Signal Family Reassessment) and feeds AC-D4 (handler outcome matrix) and AC-D5 (revised model).

*End of AC-D3.*
