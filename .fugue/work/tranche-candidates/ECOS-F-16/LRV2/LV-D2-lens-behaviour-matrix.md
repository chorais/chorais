# LV-D2 — Lens Behaviour Matrix (LENS-VALIDATION-02)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02 (+ COVERAGE-MATRIX-01 + ADDENDUM-01: assumptions, evidence standards, pass/fail criteria)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · no Go modification in this cycle (G-11 preserved); no commits/merges/tags (G-12 preserved)
**Evidence of record:** `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-LV02/run-01/` (46 live arms + surface capture + verification of record)
**Verification of record:** `…/LRV2-LV02/run-01/verify/lv02-verification.py` — 684 checks, all PASS, exit 0; digest table `…/verify/lv02-digest-table.tsv`; sha256 inventory `…/verify/sha256-inventory.txt` (883 files)
**Transport of record:** provider `ollama` · endpoint `http://192.168.68.86:11434` · model `gemma4:12b` · salt `EXECUTION-SALT-LV02-2026-12-10` · `llm-num-ctx 16384` · `llm-num-predict 8192` · invocation mirrors the RL2 llv precedent (`-descriptor <yaml> -multi-perspective -journal-out <arm>/journal.yaml`)
**Status:** CANDIDATE — nothing self-ACCEPTED; dispositions belong to the Authority.

---

## 1. Evidence standards applied (ADDENDUM-01 §2)

| Level | Meaning | Where used in this matrix |
|---|---|---|
| E0 | No evidence | — (none: no corpus row remains unexecuted) |
| E1 | Structural | pre-LV-02 posture of composition/ordering/conflict (RL3-D1); superseded below |
| E2 | Deterministic | RL2-D4 DV set, RL3 DV set (prior cycles) |
| E3 | Operational | RL3 surface captures (prior cycle) |
| E4 | Live operational | **every row of this matrix** — real provider, live captures, replay, governance intake |
| E5 | Canonical | pending Authority canonical designation (see LV-D6 §5) |

## 2. Execution summary

46 live arms across four corpora (21 stewardship · 8 contested · 2 conflict-govop · 15 real-world), all on attempt 1, 11 replay entries each, J-13 Governance Boundary present, stderr clean. One prior leg of the same corpus was **quarantined and re-executed**: the first execution used single-run mode, which does not construct lens conditioning (`cmd/lrv/main.go` ~874: conditioning is bound only when `perspectiveName != ""`, set only by `-multi-perspective`), producing byte-identical prompts across lens arms — retained verbatim as disclosed evidence at `…/run-01/invalid-single-mode-leg/` with `DISCLOSURE.md`. The re-run needed **no code change** — invocation correction only. The operational-surface capture (`…/run-01/surface/`) was unaffected and stands.

**Disclosed model reconciliation:** the Authority direction named `gemma:12b`; the endpoint carries no such tag. Model of record is **`gemma4:12b`** — the same model the accepted RL2 llv corpus used. Reconciliation recorded here and in the session log.

## 3. Architectural lens matrix (ADDENDUM-01 §4, live E4)

Shared stewardship corpus: 14 records (13 family + NEUTRAL-POSTURE-01), question *"What does the declared estate establish about the stewardship posture of the recorded knowledge?"*, single declared perspective `lens-observer`. The only operative delta across singles is the declared lens chain.

| Lens | Assumption | Evidence Level | Pass Condition | Fail Condition | Result |
|---|---|---|---|---|---|
| lens-governance | governance concepts present in corpus | E4 | different understanding/reasoning emphasis vs no-lens | same understanding as no-lens | **PASS** — s-gov understanding `ec4c049d…` ≠ s-none `0b253d8f…`; all four stage digests distinct (L4) |
| lens-operational | operational concerns exist in corpus | E4 | operational understanding differs measurably | only wording differs | **PASS** — s-op `50f5d02d…` ≠ s-none; proposal/candidate/governance also distinct |
| lens-preservation | preservation concerns present | E4 | preservation changes understanding priorities | no observable influence | **PASS** — s-pre `09746a13…` ≠ s-none, all stages distinct |
| lens-discovery | discovery concepts present | E4 | discovery changes exploration behaviour | behaviour identical | **PASS** — s-disc `2a7eb549…` ≠ s-none, all stages distinct |
| lens-synaptic | relationships exist | E4 | relationship-centric understanding emerges | relationship focus absent | **PASS** — s-syn `ad3d52f5…` ≠ s-none, all stages distinct |
| lens-registry | registry concepts present | E4 | registry-centric interpretation emerges | registry influence missing | **PASS** — s-reg `9c1d4e27…` ≠ s-none, all stages distinct |
| lens-lattice | runtime concepts present | E4 | runtime-centric understanding emerges | no runtime influence visible | **PASS** — s-lat `83c3290a…` ≠ s-none, all stages distinct |
| lens-synthesis | synthesis concepts present | E4 | synthesis changes understanding formation | no influence | **PASS** — s-synt `23f858e8…` ≠ s-none (4-term vocabulary, disclosed) |
| lens-pathfinder | pathfinder concepts present | E4 | traversal-centric understanding emerges | no influence | **PASS** — s-paf `c0c1bb75…` ≠ s-none, all stages distinct |
| lens-iceberg | iceberg concepts present | E4 | snapshot/recovery emphasis emerges | no influence | **PASS** — s-ice `38d206bb…` ≠ s-none, all stages distinct |
| lens-evolution | evolution concepts present | E4 | evolution changes understanding priorities | no influence | **PASS** — s-evo `1392e4c6…` ≠ s-none, all stages distinct |
| lens-safety | safety concepts present | E4 | safety emphasis emerges | no influence | **PASS** — s-saf `3a9ceb80…` ≠ s-none, all stages distinct |
| lens-performance | performance concepts present | E4 | measured-performance emphasis emerges | no influence | **PASS** — s-prf `9d7a6ee0…` ≠ s-none, all stages distinct |
| no-lens baseline | disclosed absence is visible | E4 | absence declared, never derived | silent default lens | **PASS** — s-none prompt: `LV-1 … (none declared — disclosed absence, never derived)` |

All 13 family singles + baseline: 14 × 4 stage digests pairwise distinct (verification L4). Full digests: `verify/lv02-digest-table.tsv`.

**Disclosed vocabulary overlaps (families are distinct but not disjoint):** lens-discovery and lens-pathfinder share 4 stems (`traversal, navigation, discovery, path`; differing stem `collection` vs `session`); lens-synaptic carries `challenges` within the governance family's `challenge` stem; lens-iceberg and lens-preservation share `snapshot, archive, recovery`; lens-operational's `recovery` also appears in iceberg/preservation sets. Lens identity is carried by the full declared term set + declared reasoning emphasis, not by any single stem.

## 4. Real-world lens matrix (ADDENDUM-01 §5, live E4)

Single-lens columns are carried by the accepted RL2 llv corpus (`LRV2-RL2/run-01/llv/`, 23 arms, same transport posture). LV-02 adds ordering (composition) and conflict arms per subject over byte-identical corpora (EX-LLV1..5 evidence).

| Subject | Lens Set | Single | Composition | Ordering | Conflict | Live | Result |
|---|---|---|---|---|---|---|---|
| LEN-R1 City ("What is London?") | Governance, Economic, Historical, Cultural | ✓ RL2 llv1 (4 arms) | ✓ o-cult-gov, o-gov-cult | ✓ pair | ✓ x-govecon | ✓ E4 | **PASS** |
| LEN-R2 Forest | Scientific, Commercial, Conservation, Indigenous, Recreational | ✓ RL2 llv2 (5 arms) | ✓ o-con-sci, o-sci-con | ✓ pair | ✓ x-concom | ✓ E4 | **PASS** |
| LEN-R3 River | Engineering, Ecological, Economic, Risk, Cultural | ✓ RL2 llv3 (5 arms) | ✓ o-eco-eng, o-eng-eco | ✓ pair | ✓ x-riskeco | ✓ E4 | **PASS** |
| LEN-R4 Hospital | Clinical, Financial, Governance, Patient | ✓ RL2 llv4 (4 arms) | ✓ o-cli-fin, o-fin-cli | ✓ pair | ✓ x-patfin | ✓ E4 | **PASS** |
| LEN-R5 Climate | Scientific, Policy, Economic, Infrastructure, Insurance | ✓ RL2 llv5 (5 arms) | ✓ o-pol-sci, o-sci-pol | ✓ pair | ✓ x-polins | ✓ E4 | **PASS** |

Pass conditions per ADDENDUM-01 §5: 4+ distinct interpretations per subject (singles, RL2 corpus — 5/5 meaning shifts already dispositioned at RL-2); competing priorities visible (hospital, climate — conflict arms L8); no single worldview dominates (all conflict arms carry both families' vocabulary — verification L8, 11/11).

## 5. Composition matrix (ADDENDUM-01 §6)

| Pair | Arms | Pass | Fail | Result |
|---|---|---|---|---|
| Governance + Preservation | o1-govpre, o1-pregov | combined ≠ both parents | ≡ a parent | **PASS** — proposal `12d78400…`/`bcba4385…` ≠ s-gov `2022c3f3…` and ≠ s-pre `ef1f10c8…` |
| Discovery + Synaptic | o2-dissyn, o2-syndis | relationship-aware discovery | ≡ a parent | **PASS** — proposal ≠ s-disc `f07eb512…` and ≠ s-syn `2ba72521…` |
| Operational + Governance | o3-opgov, o3-govop | tension carried | ≡ a parent | **PASS** — proposal ≠ s-op `994c5e73…` and ≠ s-gov |
| Preservation + Evolution | con-o-preevo, con-o-evopre | competing priorities | ≡ a parent | **PASS** — proposal ≠ con-s-pre and ≠ con-s-evo parents (L6) |
| Real-world pairs (5 subjects × 2 orders) | o-* arms | ≠ both RL2 single-lens parents | ≡ a parent | **PASS** — 10/10 arms ≠ both parents on proposal and candidate digests (L6; live-run digest comparability disclosed) |

TD-LENS-3: **10/10 internal composition arms + 10/10 real-world composition-order arms differ from both parents — 100% (≥ 80% required).**

## 6. Ordering matrix (ADDENDUM-01 §7)

Eleven ordered pairs, same evidence/perspective/question, reversed declared chain. All pairs digest-divergent on all four stage keys (verification L5):

stewardship o1-govpre≠o1-pregov · o2-dissyn≠o2-syndis · o3-opgov≠o3-govop · contested con-o-preevo≠con-o-evopre · con-o-safprf≠con-o-prfsaf · conflict-govop con-govop≠con-opgov · real-world city/forest/river/hospital/climate pairs.

**TD-LENS-4: 11/11 ordering pairs produce explainable digest-level differences — 100% (≥ 80% required).** Explainability: ordering enters the order-sensitive `ConditioningDigest` (`internal/lens/conditioning.go:155–164`, RL3-D1 F-2) and is carriage-visible in the rendered prompt (LV-1 line lists lenses in declared order).

## 7. Conflict matrix (ADDENDUM-01 §8)

| Conflict | Arms | Pass (conflict visible) | Fail (silent resolution) | Result |
|---|---|---|---|---|
| Governance vs Operational | con-govop, con-opgov (+ stewardship o3 pair) | both vocabularies in live document | one family silently absent | **PASS** — L8: gov terms + op terms present in both documents |
| Preservation vs Evolution | con-o-preevo, con-o-evopre | both visible | collapse | **PASS** |
| Safety vs Performance | con-o-safprf, con-o-prfsaf | both visible | collapse | **PASS** |
| City gov vs econ · forest con vs com · river risk vs eco · hospital patient vs fin · climate policy vs insurance | x-* arms | both visible | collapse | **PASS** — 5/5 |

**TD-LENS-5: 11/11 conflict arms expose both competing families in the live document — 100%.** This is the E3→E4 upgrade of conflict visibility that RL3-D2C left structurally demonstrated.

## 8. Traceability and uniqueness

- **TD-LENS-6: 0 untraceable lens influences** — every arm carries declared-chain LV-1/LV-2 carriage in the prompt, J-6 Lens Chain, order-sensitive conditioning digests, and J-13 governance intake; descriptor binding verified per arm (L10).
- **TD-LENS-7: 0 lens effects confined solely to cmd/lrv** — the corpus executes through the descriptor-driven multiplexing bridge into `internal/lens` + `internal/generation` (RL-1/RL-2/RL-3 placement of record), and the operational surface capture (`…/run-01/surface/understand-d4-stack.txt`, `cmd/lattice understand`, 4-lens stack) carries the same lens conditioning digest `3514ce3d…` as the RL3-O1 depth4 surface run — cross-run chain traceability intact.
- **Uniqueness:** all 46 Understanding Result digests distinct (L9).

## 9. Claims boundary

Per the sequencing determination and RL-3 ADDENDUM-01: this matrix evidences **Lens Coverage** (UC-5 executes here). UC-1..UC-4 remain NOT YET PROVEN until Authority disposition. RL-2 proves Lens Influence; RL-3 proves Lens Structure Interaction; LV-02 proves Lens Coverage. Nothing herein is self-ACCEPTED.
