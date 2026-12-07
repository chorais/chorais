# AC-D1 — Counterexample Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §4 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Assumption under test:** `Stimulus → Signal → Handler → Candidate → Governance → Evolution` as a universal behavioural law
- **Method:** attempted falsification. The catalogue seeks concrete cases where `Signal → Handler → Outcome` terminates **without** Candidate, Governance, or Evolution. Corpus-silent items are marked SILENT — never inferred into existence.

---

## 1. Primary finding (stated up front)

**Falsification succeeds.** The strongest counterexamples come from the challenged model's own source documents:

1. **The WS-E-SR review itself.** Behaviour Flow Matrix row BF-9 (Discovery telemetry, `WS-E-SR-D2` §2) records as its evolution consequence: *"None — telemetry never feeds admissibility"* (DP-2=A; ADR-0131). A flow already reviewed under the universal chain terminates at the handler with no candidate, no governance, no evolution. The universal framing was overreach even in the proposing pack.
2. **The realised dispatcher.** `DispatchOutcome` (delivered / failed / Unrouted — `lattice/internal/stimulus/dispatch.go`) is a **closed outcome space containing non-governed outcomes by design**. `Unrouted` terminates with no candidate path at all; `failed` terminates as a typed record after bounded retries (RET-1..4).
3. **SCR-9-2.** The closed handling rule for the ST-9 machinery plane mandates *exactly one of* REVAL request / lifecycle record / both / typed failure. Two of the four permitted resolutions (lifecycle record only; typed failure) are terminal — doctrine's own flagship closed-handling rule does not require candidacy.
4. **The realised handler contract.** HR-3 as written in `WS-E-SR-D4` §1 already permits handler outputs of *candidates, requests, records, or telemetry*. Three of the four permitted kinds terminate without governance intake. The contract was drafted universal-chain-compatible and still could not avoid admitting terminal outcomes.

## 2. Catalogue (commission §4 illustrative list, evaluated)

Each row: where the behaviour lives, which family serves it, what outcome class it terminates in (per AC-D2 §3 classification), and its grounding. "Grounding" cites ratified doctrine or marks the corpus SILENT.

| # | Behaviour | Signal → Handler → Outcome (terminal?) | Family / handler class | Outcome class | Grounding |
|---|---|---|---|---|---|
| CX-1 | **Tracing** | Dispatch/execution traces recorded per handler; terminate at the trace store | F-5 Runtime / Observer | Observational | SRP-3/CONC-1 boundedness; `DispatchOutcome` recording; ADDENDUM-05 §2 (record → interpret → evaluate) |
| CX-2 | **Metrics** | Counters/summaries of dispatch outcomes and handler latency; terminate | F-5 Runtime / Observer | Observational | ADR-0131 (telemetry posture; never feeds admissibility); F12-FC2 deferral |
| CX-3 | **Telemetry (general)** | Envelope-level observation telemetry; terminate | F-1/F-5/F-7 / Observer | Observational | IA-06.13/.14 (stimuli transient, never durable behavioural history by themselves) |
| CX-4 | **Replay Monitoring** | Progress/health of replay executions; terminate | F-8 Replay / Observer | Observational | DG-10 RO-1..RO-5; RAT-B4-3-15 (order-preserving re-dispatch) |
| CX-5 | **Replay Completion** | `REPLAY_COMPLETED` with RO-1..RO-5 assignment recorded; terminate — replay must never mutate the knowledge plane | F-8 Replay / Router | Observational | DG-10 replay outcomes; G-R1..G-R12; ADDENDUM-05 §7 (carriage preserved, history never re-produced) |
| CX-6 | **Audit Recording** | Outcome/lineage records of handler executions; terminate | F-8 Replay / Observer | Observational | DP-DA-F (lineage recorded without requiring candidacy); RET-2 (idempotent, no duplicate artefacts) |
| CX-7 | **Handler Failure Recovery** | Bounded retries then typed failure record; terminate | F-5 Runtime / Router | Operational | RET-1..4; `DispatchOutcome: failed`; SCR-9-2 typed-failure pattern |
| CX-8 | **Dead Letter Processing** | Unroutable signals recorded (`DISPATCH_UNROUTED`) into a bounded failure ledger; terminate — disposition of a dead signal is a recorded operational act, not a governance petition | F-5 Runtime / Router | Operational | `DispatchOutcome: Unrouted` (closed space, nothing silently dropped); HM-4 (zero-or-many handlers per type is legal posture) |
| CX-9 | **Health Monitoring** | Runtime/dispatch health signals; terminate | F-5 Runtime / Observer | Observational | SRP-3 (bounded dispatcher); F-MB44-A failure disclosure posture |
| CX-10 | **Alerting** | Threshold-breach notifications to operators; terminate at notification | F-5 Runtime / Router | Operational | Corpus SILENT on a dedicated alerting surface — classified conditionally; delivery of alerts is a consumer concern (WS-F); no candidate/governance required |
| CX-11 | **Security Monitoring / Security Watches** | Watch outcomes recorded; terminate | *No ratified family* | Observational (conditional) | Corpus SILENT — no ratified security-watch surface exists in F:15. If later commissioned, it classifies Observational/Operational with prohibited knowledge-plane effects; routed to Future Concern (see AC-D6 §4) |
| CX-12 | **Runtime Diagnostics** | Diagnostic capture of handler/route state; terminate | F-5 Runtime / Observer | Observational | CXL-1..3 (context honesty); CONC-2 (explicit outcomes) |
| CX-13 | **Usage telemetry without evidence consumption** | Usage signal observed and recorded; no IA-08 evidence carriage occurs for that emission | F-1 Usage / Observer | Observational | IA-06.13 (transient); F5 (reinforcement is evidence *vocabulary*, not an obligation) |
| CX-14 | **Governance-act observation** | `GOVERNANCE_ACT_OBSERVED` recorded as telemetry/lifecycle record; terminate — the act already happened; the signal only sees it | F-6 Governance / Governance Notifier | Observational + Governed (record) | DP-DA-C; BF-3 in WS-E-SR-D2 (evolution consequence: *recorded, never caused*) |
| CX-15 | **Threshold monitoring (runtime plane)** | Runtime health thresholds breached → alert/failure record; terminate | F-5 Runtime / Router | Operational | RET-1..4; closed outcome space |
| CX-16 | **Threshold monitoring (confidence plane) — the contrast case** | T-channel threshold crossed → Re-Evaluation Candidate created | F-4 Review / Candidate Producer | Candidate | WS-B-1-D1/D2 (T-1..T-5); DP-3=B; MUT-5 |

**CX-16 is the control row that completes the falsification:** the *same activity* (threshold monitoring) classifies Candidate on the knowledge plane (confidence channels) and Operational on the runtime plane (health thresholds). What separates them is not the activity but **which plane the outcome lands on**. The universal chain is therefore not a law about behaviour; it is the specialised law of the **knowledge-evolution plane**.

## 3. Catalogue discipline

- Every terminal outcome above is **recorded** — none is silent. Falsifying the universal chain does not falsify the closed-outcome discipline (HR-1); it refines it (AC-D5).
- No counterexample mutates the knowledge plane. That is the invariant the corpus actually protects (IA-06 §11.3; IA-05 §11.2; SR-5; MUT-1..8) — not candidacy.
- The catalogue is illustrative-complete for the commission's list plus estate-grounded additions (CX-13..CX-16); new families would repeat the method, not reopen it.

## 4. Acceptance contribution

Satisfies commission §4 (Counterexample Search) and feeds AC-D2 (assessment) and AC-D3 (family outcome matrices).

*End of AC-D1.*
