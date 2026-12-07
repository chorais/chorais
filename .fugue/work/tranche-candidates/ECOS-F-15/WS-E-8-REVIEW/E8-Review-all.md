# E8-Review-all — Consolidated WS-E-8 Review Execution Record

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) — consolidated review execution record over the complete WS-E-8 estate -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Reviewed estate:** WS-E-8-D1..D7 (seven packs, `.fugue/work/tranche-candidates/ECOS-F-15/WS-E-8/`); `lattice/internal/stimulus/behaviour/discovery.go` + additive `candidate.go` wiring; 35-test WS-E-8 battery
- **Detail packs:** E8-R-D1 (Sections A/B), E8-R-D2 (C/D), E8-R-D3 (E/F), E8-R-D4 (Section G), E8-R-D5 (RQ + VR), E8-R-D6 (findings + AC + gates + automatic failure + recommendation)

---

## 1. Verdict summary

| Review instrument | Determination |
|---|---|
| E8-RQ-1..10 (act §2) | **ALL YES** — E8-R-D5 §1 |
| VR-1..VR-5 (act §5) | **ALL DETERMINED** — VR-1 YES (nomination carriage acceptable, doctrine-disclosed, WS-E-4/WS-E-5 precedent); VR-2 YES (no lawful expansion is the correct, conservative replay posture for discovery); VR-3 YES (explanation sufficient — mandatory, digest-bound, immutable, challengeable); VR-4 YES (DC-5/DC-6 correctly NotPermitted, doctrine-determined); VR-5 YES (Discovery ≠ Knowledge proven structurally) — E8-R-D5 §2 |
| Sections A–G checklists (act §3–§4) | **ALL YES** — E8-R-D1 §1–2, E8-R-D2 §1–2, E8-R-D3 §1–2, E8-R-D4 §1 |
| AC-E8-1..15 (act §6) | **ALL SATISFIED** — E8-R-D6 §2, no criterion skipped |
| Gates A–E (act §7) | **ALL PASS** — E8-R-D6 §3 (each with per-gate refusal evidence; Gate D includes `WS-E8-R1` so forged replay identity blocks readiness) |
| Automatic failure conditions (act §8) | **NONE OCCURRED** — E8-R-D6 §4 |
| Findings (act §9) | **10 findings, all DISCLOSED ACCEPTABLE DIFFERENCE; zero defects of any commissioned class** — E8-R-D6 §1 |
| Decision thresholds (act §11) | **PASS thresholds met; no RETURN-FOR-AMENDMENT or REJECT condition triggered** — E8-R-D6 §5 |
| Fresh validation (2026-12-07) | gofmt (internal/stimulus) clean; vet clean; build ok; 43 packages ok; behaviour battery 212 PASS / 0 FAIL / 0 SKIP; WS-E-8 35/35 (26 RAT + 9 guards); prior batteries intact (WS-E-3 25, WS-E-4 29, WS-E-5 27, WS-E-6 45, WS-E-7 34) |

## 2. Recommendation

**RECOMMENDATION: PASS** — recorded only; the disposition remains the Authority's alone (E8-R-D6 §6).

## 3. Findings register (consolidated)

F-1 no lawful-expansion carve-out for discovery replay (digest binds full nomination content; deliberate divergence from the WS-E-5 posture; conservative direction — VR-2) · F-2 nomination carriage (F-7 prohibits Candidate outcomes — doctrine of record; candidacy rides F-2/F-4 via the accepted WS-E-4/WS-E-5 precedent; registry amendment remains the Authority's act) · F-3 gates A–E are executor structuring of the letterless §16 acceptance gate (mirrors the accepted WS-E-6/WS-E-7 posture) · F-4 in-memory candidate-ledger provider (carried WS-E-2 F-4 precedent) · F-5 serial deterministic posture (carried WS-E-2 F-2 precedent) · F-6 evidence polarity handler-observed and recorded verbatim (conflicts never resolved, sparsity disclosed — DI-5) · F-7 already-discovered collapse keyed on category-of-record + canonical subject set (CandidateSuppressed, RET-3, never silent) · F-8 CP-1..CP-4 consumed without scope inflation (treatment documented, not re-implemented) · F-9 digest stamping replaces handler-supplied digests (runtime-stamped replay identity, RC-1) · F-10 standing gofmt disclosure (two pre-existing offenders outside scope, untouched) — all DISCLOSED ACCEPTABLE DIFFERENCE; full register in E8-R-D6 §1.

## 4. The boundary, in one paragraph

WS-E-8 makes discovery a first-class behaviour without letting discovery conclude: a handler nominates its proposal as a commissioned discovery candidacy over the closed DC-1..DC-6 vocabulary, with doctrine-derived determinations computed from the adopted registry (drift refuses as architecture defects — the registry amendment remains the Authority's act alone); candidacy is produced only through the commissioned production gate with the evidence floor (`WS-E8-E1`), the explanation floor (`WS-E8-X1`), the self-sourcing refusal, single-nomination discipline (`WS-E5-M1`) and the runtime-stamped replay identity (RC-1) all enforced before anything is recorded, and every refusal leaves nothing behind; the mandatory, digest-bound rationale travels verbatim from proposal to record to replay and cannot be silently rewritten by runtime, handler or replay; replay re-derives the candidate from its recorded lineage and refuses fabrication in every attempted class — with no lawful-expansion carve-out, because discovery evidence is a discovery of record; the audit composes per-candidate conformance, doctrine drift and the catalogue of record, disclosing sparse evidence and unresolved conflicts while defecting violations; and candidacy terminates at governance intake with disposition `Recorded` — the closed lifecycle, the Review-only kind allow-list and the refusal of governance metadata make Discovery → Knowledge structurally impossible. The runtime may discover and propose; it may never conclude — governance alone decides (DI-4/DI-5/DI-6).

*End of E8-Review-all.*
