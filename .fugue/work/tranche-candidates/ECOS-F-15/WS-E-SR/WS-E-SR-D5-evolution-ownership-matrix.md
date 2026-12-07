# WS-E-SR-D5 — Evolution Ownership Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §10 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §4 (summary table — this pack expands it)

---

## 1. Ownership determination

Commission §10 asks WS-E's scope review to determine ownership of five evolution concerns, and to classify each as **Signal Driven / Handler Driven / Governance Driven / hybrid**. Every concern is **already owned by ratified doctrine**; WS-E realises the bindings, it does not re-own. The matrix states the full lifecycle stage-by-stage.

| Concern | Owning doctrine (unchanged) | Intake — Signal Driven | Candidacy — Handler Driven | Decision & Execution — Governance Driven | Driver classification | WS-E realisation role |
|---|---|---|---|---|---|---|
| **Engram Maturity** | IA-08 (ACA-07 D-2 supersession: IA-07 supplies evidence only); transitions only via Transition Candidates (IA-08 AC9/AC10) | Maturity evidence arrives as F-1/F-2/F-4 signals (BF-1) | Observer handlers carry evidence; Transition Candidates assembled | IA-08 evaluates; governance decides transitions; Lattice persists via succession | **Hybrid** — signal-driven intake · handler-driven candidacy · governance-driven transition | `MATURITY-EVIDENCE` handler (D4 §3); Transition-Candidate machinery binding |
| **Re-Evaluation** | D13 DP-3=B; MUT-5; DG-10 DP-R9/SD-5; ST-9 SCR-9-2; `internal/reeval` (F:9:4 engine, dormant) | Confidence deltas (F-4 `CONFIDENCE_SHIFTED`) and ST-9 REVAL requests (F-3) | Candidate Producer assembles **Re-Evaluation Candidates**; never auto-executes | Governance decides execution (DP-R9/SD-5); `internal/reeval` executes under decision | **Hybrid** — signal/threshold-driven trigger · handler-driven candidate · governance-driven execution | `REEVAL-CANDIDATE` handler; end-to-end binding of dormant `internal/evolution` + `internal/reeval` to the live handler plane (BF-2) |
| **Knowledge Decay** | ADR-0136 D1 (six-state lifecycle; decay signals → **review candidacy only**); ADR-0117 D10; ADR-0118 D7 (Synaptic relationship decay, reversible) | Staleness/decay observations arrive as F-4 signals (BF-5) | Observer produces **Review Candidates only** | Governance decides any consequence; no decay engine mutates anything | **Hybrid, candidate-locked** — signal-driven observation · governance-driven consequence (no independent handler authority) | Observer wiring only; explicit prohibition on any decay-execution surface (D7) |
| **Confidence Evolution** | WS-B-1-D1/D2/D3 (channels, thresholds T-1..T-5); DP-6=HYBRID; DP-7=B; **no formula — corpus SILENT** | T-channel movements surface as F-4 signals | Candidate Producer creates confidence candidates via thresholds | Governance-channel decides; thresholds nominate, governance disposes | **Governance-channel-driven (hybrid shape)** — signals nominate · thresholds create candidates · governance decides | Candidate plumbing only; WS-E must not mint a confidence formula (D7 prohibition) |
| **Interpretive Discovery** | DG-09 chain (Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation); DP-V10; DP-2=A (confidence never an admission stage); ADR-0131 | Admission/visibility telemetry as F-7 signals (BF-9) | Observer telemetry only | Admission itself is a governance act upstream of the signal | **Governance-driven admission · signal-driven telemetry only** | Telemetry family (F-7) activation is **Future WS-E**; machinery (`internal/discovery`) already exists |

## 2. Cross-cutting determinations

1. **No concern is purely Signal Driven.** The corpus forbids it: signals never directly modify knowledge (IA-06 §11.3, IA-05 §11.2), so a purely signal-driven evolution concern is doctrinally impossible.
2. **No concern is purely Handler Driven.** Handlers produce governed outcomes only (SR-5); a handler-owned evolution concern would violate DP-3=B and ADR-0136 D1.
3. **Every concern terminates in Governance.** The chain `Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution` is the same shape for all five; only the candidate type and decision surface differ.
4. **Doctrine is silent nowhere here.** Each ownership cell cites ratified clauses; nothing in this matrix was inferred into existence.

## 3. Architectural consequence (load-bearing for D7/D8)

There is **no mutation-engine work in WS-E**. Every evolution behaviour WS-E implements produces candidates and governance inputs; the evolution the Authority observes at WS-E exit is governance executing succession — new Events, Candidates, Transition Candidates, Confidence Candidates, lifecycle records — over immutable history.

## 4. Acceptance contribution

Satisfies commission §10 (ownership determination and driver classification) and feeds D7 (scope) and D8 (roadmap sequencing: candidacy machinery before decision surfaces).

*End of WS-E-SR-D5.*
