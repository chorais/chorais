# BR-D4 — Governance Necessity Analysis

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) — BR-2/BR-3 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions (AC-D2 BR-2/BR-3, AC-D3, AC-D5). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Answers

- **BR-2 (Must every signal reach Governance?):** **No.** Governance intake is reached only by Candidate outcomes and doctrine-mandated requests (e.g. SCR-9-2 REVAL). Observational and Operational outcomes are constrained *in advance* by closed ratified rules — governance-by-rule, not governance-by-decision (BR-D2 §3).
- **BR-3 (Must every signal cause Evolution?):** **No.** Evolution — governance-executed succession over immutable history — occurs only downstream of a governance decision. Most behavioural outcomes cause none (AC-D2 §2).

## 2. What requires governance (by decision)

| Requirement | Grounding |
|---|---|
| Any change to durable knowledge: Assertions, Relationships, Engrams, Confidence, Trust, Maturity | IA-06 §11.3; IA-05 §11.2; MUT-1..8 |
| Disposition of every Candidate (accept, reject, defer — but never ignore) | DP-3=B; DP-DA-F; DP-R9 |
| Promotion, lifecycle transitions, ratification acts | DP-DA-C; ADR-0136 D1 |
| Re-evaluation execution | DP-3=B; MUT-5; SD-5 |

## 3. What does NOT require governance (governed by rule, recorded)

| Category | Why rule-governed suffices | Grounding |
|---|---|---|
| Traces, metrics, telemetry, diagnostics | Pre-ratified posture: no admissibility feedback, bounded, recorded | ADR-0131; SRP-3; IA-06.13 |
| Audit records and replay outcomes | Recording is an obligation, not a decision | DP-DA-F; DG-10 RO-1..RO-5 |
| Retries, typed failures, dead-letter handling | Closed outcome space with pre-ratified shape | RET-1..4; SCR-9-2; `DispatchOutcome` |
| Alerts and health responses | Bounded operational acts; escalation by new stimulus if reviewable | CX-10/CX-15; AC-D3 F-5 row |
| Lifecycle **records of already-executed** acts | The decision happened upstream; the record reflects it | SCR-9-2; DP-DA-C |

## 4. The invariant that makes rule-governance safe

Rule-governed outcomes are safe without decisions **because their outcome space is closed and pre-ratified**. The safety property is not "a human/authority looked at it" but "nothing outside a ratified set can result". This is the same property that makes SCR-9-2 and `DispatchOutcome` trustworthy. Wherever a closed set cannot be stated, the outcome must route to the decision plane instead — that is the boundary rule:

> **If the outcome space can be closed by ratified doctrine, govern by rule. If it cannot be closed, it is a Candidate and governance-by-decision is required.**

## 5. Consequence for WS-E

- Governance intake remains exactly as scoped: candidate disposition surfaces (RS-16 decision-path tooling) are Core WS-E, sized for the *candidate* branch — not for the behavioural plane at large.
- The governance plane is **relieved**, not expanded: forced candidacy of operational/observational outcomes would have flooded intake with non-decisions. The revised model keeps governance decision-juice for knowledge-plane propositions — the minimal posture the Authority's §9 intent prefers.

*End of BR-D4.*
