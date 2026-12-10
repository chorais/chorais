# LV-D5 — Lens Coverage Assessment (LENS-VALIDATION-02)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02 (+ COVERAGE-MATRIX-01 + ADDENDUM-01 §2, §10, §11: evidence standards, final lens verdict taxonomy, confidence-not-coverage)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · no Go modification in this cycle (G-11 preserved); no commits/merges/tags (G-12 preserved)
**Evidence of record:** `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-LV02/run-01/` (46 live arms + surface capture) · RL2 llv estate `…/LRV2-RL2/run-01/llv/` (23 arms) · verification of record 684 PASS / 0 FAIL, exit 0
**Status:** CANDIDATE — nothing self-ACCEPTED; dispositions belong to the Authority.

---

## 1. Coverage is not confidence (ADDENDUM-01 §1)

The Addendum determines: **Coverage ≠ Confidence.** A lens may appear in a matrix and still lack sufficient evidence. This assessment therefore does not tally cells — it classifies each lens family by the **evidence level actually held** (E0–E5, ADDENDUM-01 §2) and records every asymmetry as a destinationed gap, never a hidden one.

## 2. Evidence held, by lens family (final verdict taxonomy, ADDENDUM-01 §10)

Verdict classes of record: UNEXERCISED · STRUCTURALLY EXERCISED · OPERATIONALLY EXERCISED · CANONICALLY VALIDATED. Live single-lens influence evidence is E4 for every family (LV-02 stewardship corpus, 13 family singles + baseline, all four stage digests distinct — verification L4). Canonical designation is an Authority act and is **not** claimed here.

| # | Lens family | Single-lens live (E4) | Composition live | Ordering live | Conflict live | Verdict of record |
|---|---|---|---|---|---|---|
| 1 | governance | ✓ s-gov | ✓ o1-govpre/pregov, o3-govop/opgov; RL2 city arms | ✓ 3 internal pairs | ✓ govop pair + city x-govecon | **OPERATIONALLY EXERCISED (E4)** |
| 2 | operational | ✓ s-op | ✓ o3 pair | ✓ o3 pair | ✓ govop pair | **OPERATIONALLY EXERCISED (E4)** |
| 3 | preservation | ✓ s-pre | ✓ o1 pair; contested con-o-preevo/evopre | ✓ 2 internal pairs | ✓ vs evolution | **OPERATIONALLY EXERCISED (E4)** |
| 4 | evolution | ✓ s-evo | ✓ contested preevo/evopre | ✓ contested pair | ✓ vs preservation | **OPERATIONALLY EXERCISED (E4)** |
| 5 | safety | ✓ s-saf | ✓ contested safprf/prfsaf | ✓ contested pair | ✓ vs performance | **OPERATIONALLY EXERCISED (E4)** |
| 6 | performance | ✓ s-prf | ✓ contested safprf/prfsaf | ✓ contested pair | ✓ vs safety | **OPERATIONALLY EXERCISED (E4)** |
| 7 | discovery | ✓ s-disc | ✓ o2-dissyn/syndis | ✓ o2 pair | — (gap G-1) | **OPERATIONALLY EXERCISED (E4)** |
| 8 | synaptic | ✓ s-syn | ✓ o2-syndis/dissyn | ✓ o2 pair | — (gap G-1) | **OPERATIONALLY EXERCISED (E4)** |
| 9 | registry | ✓ s-reg | — (gap G-2) | — (gap G-2) | — (gap G-2) | **OPERATIONALLY EXERCISED (E4)** |
| 10 | lattice | ✓ s-lat | — (gap G-2) | — (gap G-2) | — (gap G-2) | **OPERATIONALLY EXERCISED (E4)** |
| 11 | iceberg | ✓ s-ice | — (gap G-2) | — (gap G-2) | — (gap G-2) | **OPERATIONALLY EXERCISED (E4)** |
| 12 | synthesis | ✓ s-synt | — (gap G-2) | — (gap G-2) | — (gap G-2) | **OPERATIONALLY EXERCISED (E4)** |
| 13 | pathfinder | ✓ s-paf | — (gap G-2) | — (gap G-2) | — (gap G-2) | **OPERATIONALLY EXERCISED (E4)** |
| — | no-lens baseline | ✓ s-none (disclosed absence posture) | — | — | — | baseline of record |

Additionally, the **real-world lens families** (economic, historical, cultural, scientific, commercial, conservation, indigenous, recreational, engineering, ecological, risk, clinical, financial, patient, policy, infrastructure, insurance) hold E4 evidence through the RL2 llv singles plus the LV-02 real-world composition/ordering/conflict arms over byte-identical corpora (LV-D2 §4).

**No family remains UNEXERCISED or STRUCTURALLY EXERCISED.** Every declared lens family has live, replayable, traceable influence evidence at E4. **No family is claimed CANONICALLY VALIDATED** — canonical designation is reserved for the Authority (LV-D6 §5 carries the recommendation).

## 3. Coverage asymmetries — disclosed and destinationed, not hidden

The mandatory corpora of the commission are complete; column-level completeness beyond the mandatory set is partial. Both facts are recorded.

**Mandatory corpus status (all satisfied):**
- Architectural lens corpus (7 mandatory lenses): 7/7 live singles E4 — TD-LENS-1 100%.
- Real-world corpus (5 mandatory subjects): 5/5 live, singles from RL2 + LV-02 ordering/conflict arms — TD-LENS-2 100%.
- Composition corpus (4 mandatory pairs): Governance+Preservation, Discovery+Synaptic, Operational+Governance, Preservation+Evolution — 4/4 executed live, all ≠ both parents — TD-LENS-3 100% (≥80%).
- Ordering corpus (≥5 pairs): 11/11 ordered pairs digest-divergent and explainable — TD-LENS-4 100% (≥80%).
- Conflict corpus (3 mandatory pairs): 3/3 plus 5 real-world conflict arms, 11/11 conflict-visible — TD-LENS-5 100%.

**Destinationed gaps (the honest remainder):**

| Gap | Description | Classification (§5 taxonomy) |
|---|---|---|
| G-1 | synaptic and discovery have no conflict-pair arms (only joint composition) | Deferred To Future LRV2 |
| G-2 | registry, lattice, iceberg, synthesis, pathfinder have live singles but no composition/ordering/conflict arms | Deferred To Future LRV2 |
| G-3 | canonical (E5) designation for any lens or example — an Authority act, pending | Deferred To Authority determination |

These gaps do **not** breach any mandatory threshold: every mandatory cell of the commission is executed and PASS. They are recorded because ADDENDUM-01 §11 asks the Authority to answer *how much* and *where* lenses matter with evidence rather than assumptions — and "where" includes where the corpus is single-lens-only.

## 4. Quantitative thresholds — full tally (TD-LENS-1..7)

| Threshold | Required | Recorded | Result |
|---|---|---|---|
| TD-LENS-1 | 100% of canonical lenses exercised | 7/7 architectural lenses live E4 singles | **SATISFIED** |
| TD-LENS-2 | 100% of real-world examples exercised | 5/5 subjects live (city/forest/river/hospital/climate) | **SATISFIED** |
| TD-LENS-3 | ≥80% composition → materially different understanding | 20/20 composition/order arms ≠ both parents (10 internal + 10 real-world) — 100% | **SATISFIED** |
| TD-LENS-4 | ≥80% ordering pairs explainable differences | 11/11 pairs digest-divergent with mechanism of record (`ConditioningDigest` order-sensitivity) — 100% | **SATISFIED** |
| TD-LENS-5 | 100% conflict examples expose conflicts | 11/11 conflict arms carry both families' vocabulary live (L8) + verbatim divergence statements | **SATISFIED** |
| TD-LENS-6 | 0 untraceable lens influences | 0 — every arm: LV-1/LV-2 carriage, J-6 chain, order-sensitive digest, J-13 intake, descriptor binding (L10) | **SATISFIED** |
| TD-LENS-7 | 0 lens effects confined solely to cmd/lrv | 0 — corpus executes through descriptor bridge into `internal/lens` + `internal/generation`; surface capture `understand-d4-stack.txt` carries the same conditioning digest as RL3-O1 depth4 (`3514ce3d…`) | **SATISFIED** |

## 5. Acceptance criteria status (AC-LENS-8..15)

| AC | Requirement | Status |
|---|---|---|
| AC-LENS-8 | all canonical lenses exercised | **Held satisfied on evidence** — 7/7 E4 singles (verification L4) |
| AC-LENS-9 | all real-world lenses exercised | **Held satisfied on evidence** — RL2 singles + LV-02 arms, 5/5 subjects |
| AC-LENS-10 | all composition examples exercised | **Held satisfied on evidence** — 4/4 mandatory pairs + contested + real-world |
| AC-LENS-11 | all ordering examples exercised | **Held satisfied on evidence** — 11/11 pairs |
| AC-LENS-12 | all conflict examples exercised | **Held satisfied on evidence** — 3/3 mandatory + 5 real-world |
| AC-LENS-13 | no lens type remains structurally present but behaviourally unverified | **Held satisfied at family level** — all 13 families + baseline have live influence evidence; column-level gaps G-1/G-2 destinationed (§3), not hidden |
| AC-LENS-14 | lens effects documented through canonical examples | **Partially held** — the five real-world examples are documentation-grade (RL-2 disposition provisionally designated them Canonical Lens Reference Examples); final canonical registration rides LENS-VALIDATION-02 disposition + CE-D3 |
| AC-LENS-15 | lens effects traceable through RTM and CEM | **Held via the realisation chain of record** — RL1-D5 / RL2-D5 traceability updates (RTM-LRV2-8 materialised, CEM lens rows); LV-02 corpus itself is digest-anchored (`verify/lv02-digest-table.tsv`, sha256 inventory 883 files); consolidation of the LV-02 corpus rows into RTM/CEM rides the receipt cycle |

## 6. Answer to the Addendum's confidence questions (ADDENDUM-01 §11)

- **Do lenses matter?** Yes — every declared family changes understanding, proposals, candidates and governance intake under live conditions (LV-D3 §2).
- **How much?** Materially at every formation stage, not merely wording — pairwise-distinct stage digests across 46 arms (L4/L9).
- **Where?** In vocabulary carriage, conditioning digests, per-item salience ranking, and the formed documents — runtime, not harness (TD-LENS-7).
- **Why?** Declared vocabulary + conditioning enter generation as declared inputs; composition/ordering/conflict behaviour follows the CR-5 posture of record with no silent collapse (LV-D4).

## 7. Claims boundary

LV-02 evidences **Lens Coverage**. UC-1 (composition semantics), UC-2 (ordering semantics), UC-3 (conflict behaviour), UC-4 (stack-depth behaviour), UC-5 (canonical coverage) remain NOT YET PROVEN until Authority disposition — this assessment supplies evidence and recommendations only. Nothing herein is self-ACCEPTED.
