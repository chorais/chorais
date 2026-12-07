# WS-E-SR-D2 — Behaviour Flow Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §9 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: canonical chain superseded per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §§2, 9 — Stimulus → Signal → Handler → Outcome (recorded, classified, closed) adopted; evolution chain retained as specialised branch. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §9); canonical chain adopted per §§2–3
- **Parent review:** `WS-E-SR-review-report.md` §1.1 (canonical chain), §2, §4
- **Families referenced:** per `WS-E-SR-D1-signal-family-inventory.md` §3 (F-1..F-8)

---

## 1. Canonical chain (AMENDED per RETENTION-DISPOSITION-01 §§2–3, §9)

All flows instantiate the **adopted canonical behavioural law**:

```text
Stimulus → Signal → Handler → Outcome (recorded, classified, closed)
```

with the evolution chain as a **specialised branch**, valid where the handler's family outcome matrix permits candidacy (AC-D3 §2, adopted):

```text
... → Outcome: Candidate → Governance → Evolution
```

Within that branch, behaviour = candidate emission plus governed consequence, and **evolution itself is never a handler effect** — it is governance-executed succession over immutable history (SR-5; INV-3; DP-3=B; MUT-5; ADR-0136 D1; DP-DA-C). Outside the branch, outcomes resolve as Observational or Operational (adopted taxonomy: Observational / Operational / Candidate / Governed — RETENTION-DISPOSITION-01 §3) and terminate at the handler with recording only. Outcome class, Retention Class (RT-1..RT-4) and Replay Guarantee are independent dimensions (§4).

## 2. Flow matrix

Each row is a candidate behavioural path for WS-E realisation. "Candidate(s)" names the governed artefact the handler may produce; nothing downstream occurs without a governance act.

| # | Stimulus (ST-1) | Signal (family / type) | Handler (class per D4) | Candidate(s) / outcome | Governance step | Evolution consequence | Governing clauses |
|---|---|---|---|---|---|---|---|
| BF-1 | Understanding completion (RS-15 event completion) | F-2 Interpretation / `UNDERSTANDING_COMPLETED` (lossless projection) | Observer | Usage telemetry; maturity-evidence observation carried forward | IA-08 evaluates evidence against ACA-07/AC9/AC10 | Engram maturity transition via **Maturity Transition Candidate** only | DP-UE-C; IA-08 AC9/AC10; ADDENDUM-05 §2; RAT-B4-3-15 |
| BF-2 | Confidence shift (assessment delta, T-channel movement) | F-4 Review / `CONFIDENCE_SHIFTED` | Candidate Producer | **Re-Evaluation Candidate** (never auto-execution) | Governance decides re-evaluation (DP-R9/SD-5) | Re-evaluation executes under governance; knowledge succession via new Events | D13 DP-3=B; MUT-5; DG-10 DP-R9; WS-B-1-D1/D2/D3 (T-1..T-5) |
| BF-3 | Governance act (promotion, confidence act, ratification) | F-6 Governance / `GOVERNANCE_ACT_OBSERVED`, `ENGRAM_PROMOTED_OBSERVED` | Governance Notifier | Lifecycle record and/or telemetry; candidate inputs for downstream review | Governance already occurred — the signal only observes it | Evolution is recorded, never caused, by this family | DP-DA-C; ADR-0136 four-family set; IA-05 §11.2 |
| BF-4 | Contradiction / dissonance detected in interpretation | F-2 Interpretation / `DISSONANCE_DETECTED`, `EVIDENCE_CONTRADICTED` | Candidate Producer | **Dissonance / Maturity Transition Candidate** | Governance reviews per ADR-0136 lifecycle | Review candidacy only; state changes only by governance act | ADR-0136 D1; IA-08; DP-DA-F (mandatory candidate lineage) |
| BF-5 | Decay observation (staleness, access-pattern evidence, Synaptic relationship decay) | F-4 Review / `KNOWLEDGE_STALE_OBSERVED`, `RELATIONSHIP_DECAYED` | Observer | **Review Candidate only** | Governance decides any consequence | No decay engine mutates anything; relationship decay is reversible (ADR-0118 D7) | ADR-0136 D1; ADR-0117 D10; ADR-0118 D7 |
| BF-6 | Relationship change (established, strengthened, weakened) | F-4 Review / `RELATIONSHIP_ESTABLISHED`, `RELATIONSHIP_CHANGED` | Observer | Review candidacy / evidence carried to IA-08 | Governance decides | Maturity/review consequences only through Transition Candidates | IA-08; ADR-0118 D7; IA-06 §11.3 |
| BF-7 | Machinery trigger (ST-9-1..7 typed stimulus) | F-3 Lifecycle / ST-9 machinery types (SIF-9-1..6 identity) | Router (closed handling) | Exactly one of: REVAL request / lifecycle record / both / **typed failure** (SCR-9-2) | Governance evaluates request | ECOS-LIFECYCLE record materialised; re-evaluation only if decided | ST-9; SCR-9-2; SIG-4 |
| BF-8 | Replay request (audit, verification, recovery) | F-8 Replay / `REPLAY_REQUESTED` → `REPLAY_COMPLETED` | Router → Audit handler | Replay execution with outcome classification **RO-1..RO-5**; audit trail | Governance consumes replay evidence as required | No knowledge change; history re-derivation only (Historical vs Replay source preserved) | DG-10 RO-1..RO-5; G-R1..G-R12; RAT-B4-3-15; ADDENDUM-05 §7 |
| BF-9 | Discovery / visibility admission (governance-driven) | F-7 Discovery / `DISCOVERY_ADMISSION_OBSERVED` | Observer | Telemetry only | Admission itself is a governance act upstream | None — telemetry never feeds admissibility | DP-2=A; DP-V10; DG-09 chain; ADR-0131 |
| BF-10 | Handler / dispatch failure | F-5 Runtime / `HANDLER_FAILED`, `DISPATCH_UNROUTED` | Router | Typed failure record; closed outcome (delivered / failed / Unrouted — nothing silently dropped) | Governance reviews failures as required | No partial or hidden state retained | SRP-3/CONC-1; RET-1..4; `dispatch.go` DispatchOutcome; SCR-9-2 (failure pattern); F-MB44-A disclosure |
| BF-11 | Unroutable signal / dead-letter (ADDED per AC-D6 §2, adopted) | F-5 Runtime / `DISPATCH_UNROUTED`, typed failures | Router (`DEAD-LETTER`) | Dead-letter ledger entry (Retention RT-3 Historical; RL-1 identifiers embedded) — **Operational outcome, terminal** | Only if a new reviewable stimulus is emitted (HR-8) | None — recorded operational closure | `DispatchOutcome`; AC-D1 CX-8; WS-E-RT-D2 F-5; RL-1 |

## 3. Prohibitions binding every flow

1. **No direct mutation.** Stimulus Events shall not directly modify Assertions, Relationships, Engrams, Confidence, Trust or Maturity (IA-06 §11.3, AC14); Signals do not modify Knowledge (IA-05 §11.2).
2. **No auto-execution.** Re-evaluation never auto-executes (DP-3=B; MUT-5); promotion never automatic or threshold-driven (DP-DA-C).
3. **No silent outcome.** Every dispatch resolves inside the closed outcome space; every handler execution resolves to a governed outcome or a typed failure (D4 HR-1, generalising SCR-9-2).
4. **No new authority.** Flows may not mint record classes (SIG-2), confidence formulae (corpus SILENT — WS-B-1-D3), or governance surfaces (DG-10 D7 prohibitions).
5. **Source honesty.** Replay-sourced signals are labelled `Source: Replay` and never re-produce history (ADDENDUM-05 §7; `envelope.go` L70–75).

## 4. Rows not enumerated

This matrix is the reviewed candidate set, not a closed registry. Additional flows (e.g. lifecycle-advanced observations BF-7/BF-3 hybrids) follow the same chain and prohibitions; any addition at WS-E implementation is recorded, not assumed (types are recorded-not-enumerated — D3 §1).

## 5. Acceptance contribution

Satisfies commission §9 (mapping Stimulus → Signal → Handler → Outcome for all candidate behavioural paths) and feeds D3/D4/D6/D8.

*End of WS-E-SR-D2.*
