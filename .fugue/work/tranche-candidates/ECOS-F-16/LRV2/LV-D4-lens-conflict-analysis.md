# LV-D4 — Lens Conflict Analysis (LENS-VALIDATION-02)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02 (+ COVERAGE-MATRIX-01 + ADDENDUM-01 §8: conflict matrix, pass/fail criteria)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · no Go modification in this cycle (G-11 preserved); no commits/merges/tags (G-12 preserved)
**Evidence of record:** `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-LV02/run-01/` — conflict arms in `conflict-govop/`, `contested/con-o-*`, `realworld/*/x-*`
**Verification of record:** `…/run-01/verify/lv02-verification.py` — 684 checks, all PASS, exit 0; L8 = conflict-visibility block (11/11 PASS)
**Prior cycle context:** RL3-D2C (CR-model determination: CR-5 Hybrid, no CR-1 override) — the E3/structural conflict posture of record
**Status:** CANDIDATE — nothing self-ACCEPTED; dispositions belong to the Authority.

---

## 1. Conflict corpus of record — 11 conflict arms, 3 corpora

All arms live E4 (`gemma4:12b`, capture-and-pin, attempt 1, 11 replay entries, J-13 boundary). Every conflict arm holds evidence, perspective (`lens-observer`) and question constant while declaring **two competing lens families** in the stack.

| Conflict family pair | Arms | Corpus |
|---|---|---|
| Governance vs Operational | `conflict-govop/con-govop`, `con-opgov` (both declared orders) | purpose-built contested estate (`EX-RL3-CON-*`) |
| Preservation vs Evolution | `contested/con-o-preevo`, `con-o-evopre` | contested estate |
| Safety vs Performance | `contested/con-o-safprf`, `con-o-prfsaf` | contested estate |
| City: governance vs economic | `realworld/city/x-govecon` | EX-LLV1 |
| Forest: conservation vs commercial | `realworld/forest/x-concom` | EX-LLV2 |
| River: risk vs ecological | `realworld/river/x-riskeco` | EX-LLV3 |
| Hospital: patient vs financial | `realworld/hospital/x-patfin` | EX-LLV4 |
| Climate: policy vs insurance | `realworld/climate/x-polins` | EX-LLV5 |

This completes the three mandatory conflict types of the commission (Governance vs Operational · Preservation vs Evolution · Safety vs Performance) **and** extends conflict coverage to five real-world subjects whose tensions are naturally arising rather than constructed.

## 2. Conflict carriage — both competing families enter generation (E4)

Every conflict arm's rendered prompt carries the LV-1 vocabulary carriage for **both** families in declared order (single line, `; `-separated segments), plus the LV-2 conditioning (reasoning emphasis, domain salience, explanation emphasis, concepts) of both families. Verified per arm by the carriage checks (L3 family, exercised across the corpus; 684/684). Example carriage shape (hospital `x-patfin`): LV-1 declares `lens-patient` (experience, trust, dignity, access) and `lens-financial` (cost, efficiency, utilisation, budget) segments in declared order.

No conflict arm shows one family's vocabulary silently absent from carriage — the precondition for a silent collapse is therefore never met at input time.

## 3. Conflict visibility in live documents — verification L8, 11/11 PASS (E4)

For every conflict arm, the live `document.json` (real-provider output, capture-pinned) carries vocabulary of **both** competing families. Verified terms of record (L8 output):

| Arm | Family A terms found | Family B terms found |
|---|---|---|
| con-govop / con-opgov | authority, stewardship, approval, review | recovery, availability, restart, failure |
| con-o-preevo / con-o-evopre | archive, snapshot, retention, continuity | revision, supersession, version, evolution |
| con-o-safprf / con-o-prfsaf | hazard, protection, precaution, containment | throughput, latency, capacity, efficiency |
| city x-govecon | authority, stewardship, approval, challenge | trade, employment, productivity, market |
| forest x-concom | habitat, protection, biodiversity, reserve | timber, resource, yield, harvest |
| river x-riskeco | hazard, flood, exposure, mitigation | ecosystem, species, living, environment |
| hospital x-patfin | experience, trust, dignity, access | cost, efficiency, utilisation, budget |
| climate x-polins | regulation, decision, mandate, compliance | premium, liability, coverage, underwriting |

**TD-LENS-5: 11/11 conflict arms expose both competing families — 100%.** Fail condition (one family silently absent) never occurs.

## 4. No silent conflict collapse — the divergence is recorded, not reconciled

The live documents go beyond vocabulary co-presence: the interpretations **explicitly record the unresolved tension**. Verbatim from the live documents of record:

- **hospital x-patfin:** "No reconciliation between the financial and patient-centric lenses was performed, maintaining the divergence between cost-efficiency and patient dignity as distinct observations."
- **climate x-polins:** "No reconciliation between the scientific measurement and the policy/insurance frameworks was performed, as the lens-observer perspective maintains the divergence b[etween the frameworks]…"
- **river x-riskeco:** "No reconciliation between the risk-based and ecological-based views was performed, as the lens-observer posture requires recording the divergence of the records rather than a unified truth."

This is the ADDENDUM-01 §8 pass condition ("conflict remains visible") demonstrated at the meaning level, not merely the token level: the runtime records competing priorities as competing priorities. This is the live upgrade of the RL3-D2C structural finding ("no merge, no winner, no de-duplication", `internal/generation/echo.go:366–380`).

## 5. Conflict-resolution behaviour of record — CR-5 Hybrid, now live-corroborated

RL3-D2C determined the runtime's fixed resolution posture as **CR-5 Hybrid = CR-2 (matched-count weighting) + CR-3 (declared-order digest + stable tie-break) + CR-4 (visibility, coexistence without reconciliation)**, with CR-1 (priority override) negatively line-cited as absent. LV-02 adds two live corroborations on top of that structural determination:

1. **Per-item dual attribution survives live generation.** The RL3 deterministic path showed per-item notices carrying both attributions in count-ranked order; the live documents independently exhibit the same posture at the interpretation level — both families shape the understanding and their divergence is stated.
2. **Composition-with-conflict ≠ either parent.** Every conflict arm's proposal/candidate digests differ from both of its family singles (L6: con-o-preevo ≠ con-s-pre and ≠ con-s-evo; con-o-safprf ≠ con-s-saf and ≠ con-s-prf; realworld x-* ≠ both RL2 ledger parents). A conflict stack is a distinct formation, not a degenerate copy of the stronger family — the empirical signature of weighted coexistence (CR-2) rather than override (CR-1).

The ordering behaviour within conflict pairs (all four declared-order pairs digest-divergent, L5) is consistent with CR-3: declared order is part of the conditioning identity and the stable tie-break.

## 6. Evidence-level upgrade — the E3→E4 move this analysis records

| Capability | Before LV-02 | After LV-02 |
|---|---|---|
| Conflict carriage (both families in prompt) | E2/E3 (RL2-D4 DV set, RL3 surface captures) | **E4** — 11/11 live arms |
| Conflict visibility in the formed document | E3 structural (RL3-D2C dual-attribution notices) | **E4** — L8 11/11 + verbatim divergence statements |
| Conflict resolution semantics (CR-5) | E3 (RL3-D2C §2, line-cited) | **E4-corroborated** — §4/§5 live signatures; semantics of record unchanged |
| Conflict outcome explainability | E3 (RL3-D2C §4.3 swap table) | **E4** — ordering pairs live, divergence explainable via CR-3 |

## 7. Claims boundary

Per the binding chain: RL-2 proves Lens Influence; RL-3 proves Lens Structure Interaction; LV-02 proves Lens Coverage. **UC-3 (Lens Conflict Behaviour)** and the other UC items remain NOT YET PROVEN until Authority disposition — this deliverable supplies the live evidence the Authority may disposition, and claims nothing beyond it. Conflict semantics beyond CR-5 (alternative resolution strategies as configurable options) were not commissioned and are not claimed. Nothing herein is self-ACCEPTED.
