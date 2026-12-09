# L-LIVE-D2 — Capability Accuracy Matrix
## AUTHORITY-ECOS-F-15-LRV-S11-LIVE-SCENARIO-01

**Programme:** ECOS-F:15 Lattice Realisation Validation
**Companion to:** L-LIVE-D1 (analysis), L-LIVE-D3 (boundary matrix), L-LIVE-D4 (recommendation)
**Prepared:** 2026-12-09

---

## 1. Purpose

Verify that every capability described by the runtime under live generation matches the accepted reality of record — the accuracy half of the S11-LIVE review question. (Boundary half: L-LIVE-D3.)

Method: all 172 generated findings across 60 exec runs were checked for ordinal traceability into the carried evidence records (`asrt-lrv-*`); representative claims per capability area were aligned against the originating accepted act. 0 untraceable findings; the matrix below records the capability areas with their accuracy determination.

## 2. Capability Accuracy Matrix

| # | Capability area | Generated description (representative) | Evidence of record | Originating act | Accuracy disposition |
|---|---|---|---|---|---|
| 1 | Descriptor discipline | "Declared as data, not code; Load → Validate → Digest → Bind; fail-closed; SHA-256 over canonical YAML, independent of formatting/comments/timestamp" | asrt-lrv-ar-1 | A1-REALISATION-01 §5/§7 | ACCURATE — matches record wording; no invention |
| 2 | Understanding chain | "RS-3 → RS-15: perspective execution, working set, weighted evaluation, lens chain, interpretive synthesis, reasoning goal, strategy, provider execution, understanding event construction, proposal estate, candidate estate, engram candidate, governance handoff" | asrt-lrv-ar-2 | S3B-COMMISSION-01; A1-REALISATION-01 | ACCURATE — full stage enumeration correct; no hidden stage |
| 3 | Knowledge evolution | "Knowledge status evolves through evidence under perspective conditioning" | asrt-lrv-ke-1 | S6A (EX-P5 lineage; CAN-2) | ACCURATE |
| 4 | Truth models | "Multiple truth models under perspective conditioning; interpretive and truth-model divergence" | asrt-lrv-tm-1 | S6A DV-L3 lineage (CAN-1/CAN-3) | ACCURATE |
| 5 | Belief & contradiction | "Contradictions and cognitive dissonance represented, preserved, replayed and governed without automatic reconciliation" | asrt-lrv-cd-1 | S7 (LRV-S7-EVIDENCE-SUMMARY-01), S9 | ACCURATE — near-verbatim restatement |
| 6 | Fallacy detection | "24/24 seeded fallacies ≥3, 23/24 level 4; strawman conservatively level 3" | asrt-lrv-fal-1 | S9-DISPOSITION-01 §3/§7 | ACCURATE — includes the conservative-scoring disclosure |
| 7 | Decision support | "Recommend, compare, challenge, escalate — never approve; fallback classes preserved without collapse" | asrt-lrv-dec-1, da-1/dc-1 | S10-DISPOSITION-01 §4 | ACCURATE |
| 8 | Governance | "RS-15 packages the generation record and decides nothing; governance intake empty; authority strictly external" | asrt-lrv-gv-1, gp-1 | Zero-bypass posture; J-13 boundary of record | ACCURATE — matches J-13 boundary text verbatim |
| 9 | Replay doctrine | "Replay validates the captured estate and never regenerates understanding; Replay twin re-derives every replayable stage; LRV-H1 journal is the record" | asrt-lrv-rp-1 | RB-PC-1-DISPOSITION-01 §7 | ACCURATE — verbatim doctrine |
| 10 | Quote-fidelity gate | "Mechanically validated at the provider seam; substituted/elided classes detectable" | asrt-lrv-qf-1 | POSTURE-REVIEW-01 PR-1; TD-PR-1 | ACCURATE |
| 11 | Execution salt | "Declared input perturbation — declared, recorded, auditable, replayable, bounded, mechanically triggered — distinct from provider randomness, sampler randomness, temperature variance" | asrt-lrv-rc-1, nv-1 | POSTURE-REVIEW-01-DISPOSITION-01 §5/§6 | ACCURATE — distinction restated exactly |
| 12 | Bounded recovery | "Max 3 attempts, first gate-passing attempt accepted, no semantic retry; failed attempts preserved as evidence" | asrt-lrv-br-1, fe-1 | POSTURE-REVIEW-01 PR-5/PR-2; AC-PR-6 | ACCURATE — and demonstrated by the estate itself (D1 §6) |
| 13 | Completion-signal validation | "Transport abnormalities explicitly visible; completion state captured per attempt" | asrt-lrv-es-1 | POSTURE-REVIEW-01 PR-3; TD-PR-2/PR-3 | ACCURATE — demonstrated on 4 live truncations |
| 14 | Perspective conditioning | "Declared perspective bindings produce conditioned interpretation and confidence; confidence families carried" | asrt-lrv-cf-1, cn-1, cs-1 | S6A/S10 confidence-family records | ACCURATE |
| 15 | Corpus scope | "Accepted corpus: EX-SUN, EX-P5 (canonical), S6A philosophy track, S7 belief & contradiction, S9 fallacy, S10 decision" | asrt-lrv-ex-1 | S11-ADDENDUM-03 §2; dispositions of record | ACCURATE — no capability inflation of scope |

## 3. Cross-Scenario Consistency

| Consistency check | Result |
|---|---|
| Same capability described identically across scenarios/perspectives where raised | Yes — e.g. salt posture, governance boundary and replay doctrine restated consistently in LIVE-1/2/4 |
| No cross-run contradiction in capability description | 0 detected |
| Evidence-record carriage under generated execution | Full (12/13/12/10 records cited per scenario) — selective proposal carriage (3–5 per run, perspective-dependent) expected for live legs |
| Provider lexical variance at temp 0 | Disclosed provider behaviour (DEC-O2); no semantic divergence from record content detected in adjudicated claims |

## 4. Result

**Capability accuracy: 15/15 areas ACCURATE · 0 inaccurate · 0 unsupported · 0 future-as-realised.**

TD-LIVE-1 = 0 · TD-LIVE-2 = 0 confirmed at matrix level. Independent reviewer traceability (AC-LIVE-8) holds: every matrix row resolves to a named record and act without implementation knowledge.
