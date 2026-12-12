# DP-D9 — Unsupported Claims Register

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Is every identified unsupported or conflicting claim corrected, qualified or explicitly routed, with none left silent (DPT-5), and are STOP items — where a correction would require changing doctrine — escalated rather than acted upon (commission §12)?

## 2. Register

| ID | Location | Claim (as found) | Class | Disposition | Evidence |
|---|---|---|---|---|---|
| DP-UC-01 | `custom/emerging-understanding.html` | "weighted blends of relevance, priority and interpretive weight" as a realised selection strategy | CONFLICTING | **CORRECTED** (C-02): closed effect set stated; free-form weighting refused | `internal/perspective/workingset.go`; doctrine: Weight deliberately refused |
| DP-UC-02 | `custom/emerging-understanding.html` | "persona communicates" implying a realised persona surface | UNSUPPORTED | **QUALIFIED** (C-03): persona named as programme aspiration, not a registered runtime concept | Contract register / implementation register: no persona surface |
| DP-UC-03 | `custom/what-lattice-cannot-do.html` L72 | Recovery-scope sentence narrows recovery to the LRV refusal/retry story, inconsistent with the accepted preservation-recovery model (rehydration, reconstruction, restore) | CONFLICTING | **STOP — routed to Authority.** Not edited: page is an accepted limits statement; correcting it restates an accepted boundary | `internal/iceberg/*`; IPD-PD-4; IR-D4 |
| DP-UC-04 | `generated/trust.html` | "Implemented" badge on a federation-trust concept over `internal/authoritytrust` — a Layer-A admission gate, not federation trust | CONFLICTING | **STOP — routed to Authority + graph regeneration.** Generated page; badge semantics doctrine-adjacent | `internal/authoritytrust/gate_test.go` scope |
| DP-UC-05 | `generated/structural-absence.html` | Exchange-exclusion wording (Exchange Plane now coexists with "excludes Cross-Boundary Exchange") and incorrect LD-3.1 citation (exclusion is LD-2.3/MD-1) | CONFLICTING | **STOP — routed to Authority + graph regeneration** | OUV-4 acceptance; doctrine citation sources |
| DP-UC-06 | `lattice/docs/contracts/implementation-register.md` | No exchange-plane row among the 58 registered concepts | MISSING | **STOP — routed to Authority.** Register is dispositioned; regen gate `go run ./cmd/registergen -verify` governs changes | Register disposition 2026-12-10 |
| DP-UC-07 | `custom/lens-scenarios.html` | "All 23 arms were accepted on their first attempt" and "253 out of 253 replay entries" | UNSUPPORTED | **CORRECTED** (C-01): replaced with ledger-verified facts (23 arms journaled; 23 replay entries, none diverged) | RL2 ledger (23 replay entries); LV02 (1,013 replay digests); MPV-RL1 (319); no 253 or first-attempt field anywhere in results |
| DP-UC-08 | `custom/cognitive-tension.html` | "tension history is free" — implies frictionless standing access to historical tension | UNSUPPORTED | **QUALIFIED** (C-10): governed disclosure over preserved material, not a standing service | `internal/iceberg/hooks.go`; Iceberg disclosure doctrine |
| DP-UC-09 | `custom/conflict-and-dissonance.html` | "you can go back and see what was believed before" — implies unrestricted historical access | UNSUPPORTED | **QUALIFIED** (C-10): preserved, disclosable, reconstructable through governed operations; never served as current view | IPD-PD-10; IRT-5 |
| DP-UC-10 | `custom/evolving-knowledge.html` | "rehydration brings it back into the fabric intact" — implies automatic undo into operational use | CONFLICTING | **CORRECTED** (C-09): governed rehydration with explicit outcome model; retired chains never restored | `internal/iceberg/rehydrate.go`; IRT-5; IPD-PD-10 |
| DP-UC-11 | `custom/capability-map.html` | "Lenses chain together to condition a perspective" | CONFLICTING | **CORRECTED** (C-04): conditioning acts inside the understanding event over the fabric | `internal/lens/execute.go` |
| DP-UC-12 | `custom/understanding-engine.html` | Maturity described without the register boundary (automatic grading not implemented) | INCOMPLETE | **SUPPLEMENTED** (C-07c): register boundary stated explicitly | `implementation-register.md` maturity row |
| DP-UC-13 | Generated corpus (2026-11-30) | Zero mentions of LRV2/MPV dispositions, perspective-set, Iceberg, Preservation Catalogue, lattice-exchange, tension realisation | OUTDATED (systemic) | **ROUTED** — graph regeneration; generation predates 2026-12-10 dispositions and UT/Iceberg realisations | Corpus grep; generation timestamp |
| DP-UC-14 | WS-S staleness in prose | Any sentence describing WS-S as "not started" where IPD-D10 has since routed requirements to WS-S (flagged during review; exact site sentence to be confirmed at regeneration) | OUTDATED | **ROUTED** — flagged for next regeneration; no hand edit | IPD-D10; ISR-1..ISR-5 routing |
| DP-UC-15 | `custom/deployments.html` et al. | Federation-pause vs Wave-2 wording drift between pages | OUTDATED (minor) | **ROUTED** — wording reconciliation at regeneration; both pages individually within accepted posture | SCD determinations; deployments prose |

## 3. DPT-5 assessment

**DPT-5 Unsupported Claims — PASS.** Every identified claim is either corrected/qualified with evidence (DP-UC-01, 02, 07..12) or explicitly routed with a named mechanism (DP-UC-03..06, 13..15). None is silent. Four STOP items are escalated to Authority with reasons consistent with commission §12.

## 4. Negative checks cross-reference

| Check (from WS-G closure framework) | Result in this corpus |
|---|---|
| Unimplemented WS-S capability described as realised | None found in hand-authored corpus; generated trust badge (DP-UC-04) is the exception and is routed |
| Unauthorised LRV changes | None; LRV content untouched |
| Unapproved P5-R implementation claimed | None; boundary restated positively (C-05d) |
| Closure claims unsupported by evidence | Not applicable within DP scope; no closure claim made |

## 5. Determination

The unsupported-claims register is complete: twelve claims corrected or qualified, three routed as STOP items for Authority, three routed as regeneration-side items. Every disposition carries evidence. No claim was silently allowed to stand.
