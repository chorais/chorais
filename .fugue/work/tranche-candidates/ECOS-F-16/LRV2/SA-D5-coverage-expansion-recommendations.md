# SA-D5 — Coverage Expansion Recommendations

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §7 (SA-D5)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Rules Observed

- Every recommendation is **traceable to evidence** (AC-SA-6): each cites the SA-D1 row and the verified artefacts that motivated it.
- Recommendations are ordered by evidence value. Nothing here is executed in this audit — G-11 forbids implementation during evidence execution; commissioning any of these is an Authority act.

## 2. Recommendations

| # | Recommendation | Traceability | Priority rationale |
|---|---|---|---|
| R1 | **Absence-preservation operational arm**: add a targeted absence arm to a future OUV-class corpus (one `fa-absence` record family through intake, refusal, and replay) or explicitly reclassify absence as harness-scoped in the implementation register | SA-D2 D1; SA-D1 S7; verified 0 `fa-absence` records vs LLM-DARK-D2 dark validation | Sharpest dormancy finding; collections/absence asymmetry is the clearest live instance of the lens pattern |
| R2 | **Discovery formation-influence differential**: same-corpus runs with discovery output present vs absent, holding evidence/perspective/questions constant, demonstrating whether formation changes | SA-D3 SO-1; SA-D4 broken-at Influence; FD-DISCOVERY-RESULT records (OUV-1) | Closes the last Structure→Influence gap in a runtime-active mandatory area |
| R3 | **Relationship formation-influence differential**: operational runs exercising relationship challenge/transition with formation outcomes recorded, vs. baseline without relationship semantics active | SA-D3 SO-2; FA-RELATIONSHIP estate records; CAN-10; LLM-DARK-D3 | Second and last SR-2 row; relationship semantics are central to WS-G service surfaces |
| R4 | **EX-CONF and EX-EXCH canonical examples** (already planned in CE-D2 GAP-1/GAP-2): dedicated canonical examples for Confidence Families and Exchange | CE-D1 partial bands; CE-D2 GAP-1..8; SA-D1 M3/M7 notes | Converts the two remaining doc-layer gaps of the coverage-enrichment programme of record |
| R5 | **Exercise-or-document disposition for zero-importer packages** (`platform`, `record`, `contract`, `behaviourgen`, `certify`): either a minimal exercise arm or an explicit implementation-register entry declaring tooling/reserved status | SA-D2 D2/D7/D8/D9/D10; import graph | Prevents every future substance audit from re-deriving the same classification |
| R6 | **Topology and lifecycle command-surface decision**: either commission a minimal operational arm or record both as non-operational support surfaces | SA-D2 D3/D4; import graph; 0 OUV evidence | Same rationale as R5, for import-active-but-evidence-silent packages |
| R7 | **WS-G documentation naming note**: `ontology` (and the stewardship service-families `iceberg`/`synaptic`/`pathfinder`/`synthesis`) must be documented as service-families/lens-families of the stewardship model — NOT as distinct runtime services — wherever WS-G surfaces name them | SA-D1 M13; verified zero runtime code outside `cmd/lrv/main.go` lens vocabulary; stewardship model of record | Prevents future users/agents from inferring runtime services that do not exist |
| R8 | **Trust fabric stays WS-S**: record Trust fabric as SR-5 by scope boundary (OUV-4 ADDENDUM-02 §11), to be revisited only when WS-S activates | SA-D3 NE-2; SA-D1 M17b | Scope boundary of record; prevents premature evaluation claims |
| R9 | **Perspective boundaries stay on the register**: multi-perspective conditioning remains NOT exercised (OA-D7 #3) and the P-4 descriptor harness coupling remains disclosed (OA-G2 AM-4); both should persist into WS-G planning rather than be silently dropped | SA-D1 M1/S6 notes; OA-D7; RL-1 disposition | Claims-boundary preservation |
| R10 | **Persist this audit's SR-classification into the next coverage cycle**: rerun the substance audit (or fold SR columns into CE-D1) when the LRV2 assessment disposes and again before WS-G activation, so the dormant/structurally-only registers stay live | SA-D1 §6; commission §9/§10 intent | The audit is a snapshot of HEAD `559619a`; it must not ossify |

## 3. Explicitly NOT Recommended Here

- No code changes (G-11).
- No new lens work — LV-02 concluded FULLY EXERCISED; OA-V7 asymmetries remain documented of record.
- No reclassification pressure on SR-1 rows: their evidence stands; nothing in this audit weakens any accepted determination.
