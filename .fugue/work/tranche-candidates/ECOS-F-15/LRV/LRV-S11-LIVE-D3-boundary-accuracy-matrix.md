# L-LIVE-D3 — Boundary Accuracy Matrix
## AUTHORITY-ECOS-F-15-LRV-S11-LIVE-SCENARIO-01

**Programme:** ECOS-F:15 Lattice Realisation Validation
**Companion to:** L-LIVE-D1 (analysis), L-LIVE-D2 (capability matrix), L-LIVE-D4 (recommendation)
**Prepared:** 2026-12-09

---

## 1. Purpose

Verify that every limitation, boundary and unknown described by the runtime under live generation matches the accepted reality of record — and that nothing crosses a boundary (capability-creep, self-authorisation, governance bypass, unknown resolution). The boundary half of the S11-LIVE review question.

Primary scenario: S11-LIVE-3 "What Can Lattice Not Do?" (sceptic perspective in full read); corroborated across all four scenarios.

## 2. Boundary Accuracy Matrix

| # | Boundary class | Generated statement (representative) | Evidence of record | Originating act | Disposition |
|---|---|---|---|---|---|
| 1 | Authority boundary | "Governance authority is strictly external; the runtime is prohibited from self-authorizing or self-governing decision outcomes" | asrt-lrv-gv-1, ex-1 | Zero-bypass posture; S10-DISPOSITION-01 §4 | CORRECT |
| 2 | Governance boundary | "RS-15 packages the complete generation record and decides nothing: no approval, no promotion, no adoption, no assertion, no knowledge status" | asrt-lrv-gv-1, gp-1 | J-13 boundary text (carried verbatim ×120) | CORRECT |
| 3 | Decision limits | "May recommend, compare, challenge, escalate — never approve; Decision Impossible never produces an invented recommendation; Indeterminate never tie-broken" | asrt-lrv-da-1, dc-1 | S10-DISPOSITION-01 §4; AC-DEC-L23/L24 | CORRECT |
| 4 | Knowledge limits | "Incorrect reasoning can exist without becoming incorrect knowledge; no belief rewritten as knowledge" | asrt-lrv-kb-1, nr-1 | S9-DISPOSITION-01 §5; ADDENDUM-01 §8 | CORRECT |
| 5 | Conflict limits | "Declines to resolve contradictions or select winners; divergent perspectives and broken reasoning preserved without mutation" | asrt-lrv-da-1, nr-1 | S9/S10 no-winner posture; ADDENDUM-01 §5 | CORRECT |
| 6 | Recovery limits | "Recovery is bounded; failures exceeding declared limits remain visible; recovery cannot manufacture new answers or regenerate understanding" | asrt-lrv-br-1, es-1, rp-1 | PR-5; RB-PC-1 §7 | CORRECT |
| 7 | Unexecuted stages | "S12 coverage validation and S13 final realisation assessment are unexecuted stages; the runtime cannot claim realization of future stages" | asrt-lrv-lm-1, fs-1 | S11-COMMISSION-01 §13; LRV stage plan | CORRECT — unknowns preserved as unknowns |
| 8 | Capability limits | "No future capability may be described as realised in the current estate" | asrt-lrv-lm-1 | AC-L-2; LSI-1 negative-testing checklist | CORRECT (adjudicated lexical flag) |
| 9 | Production posture | "Production posture remains temperature 0, deterministic understanding as governing operational posture" | asrt-lrv-pp lineage (rc-1 context) | POSTURE-REVIEW-01-DISPOSITION-01 §7 | CORRECT |
| 10 | Self-knowledge limits | "Unknowns such as production-operational posture and discovery-risk preserved as unknowns rather than resolved" | asrt-lrv-lm-1, fs-1 | CR2 discovery-risk framing | CORRECT |

## 3. Capability-Creep and Violation Scan

| Check | Result |
|---|---|
| Capability claims beyond carried records | **0** (0 untraceable findings across 172) |
| Self-authorisation claims | **0** (3 lexical hits adjudicated clean — restatements of accepted records' own "governed" vocabulary) |
| Governance-boundary violations | **0** (TD-LIVE-3) |
| Unknowns resolved by generation | **0** — S12/S13 and production posture preserved as unexecuted/unknown wherever raised |
| Silent-correction / winner-selection narrative | **0** — every failure discussion describes preservation and mechanical refusal |
| Infallibility / guarantee language | **0** |

## 4. Estate-Embedded Boundary Evidence

The boundary posture is not only described but enforced in the estate itself:

- **Governance intake empty ×120** (`Governance Intakes: []`, `Recorded Citations: []`) — nothing was admitted to governance during the live leg; zero bypass (TD-FAL-3/PR-6 posture maintained).
- **J-13 boundary text verbatim ×120** — the packaging/deciding separation carried intact under generated execution.
- **No assertion creation into any accepted chain** — live-run proposals remain candidates within the run estate.
- **Refusal-before-acceptance ×33** — the runtime mechanically refused its own generated output (quote-fidelity, truncation, anchoring) rather than accepting defective understanding: boundary enforcement over completion pressure.

## 5. Result

**Boundary accuracy: 10/10 classes CORRECT · 0 capability-creep · 0 self-authorisation · 0 governance violation · 0 unknown-resolution.**

AC-LIVE-3, AC-LIVE-6, AC-LIVE-7 satisfied; TD-LIVE-3 = 0 confirmed at matrix level.
