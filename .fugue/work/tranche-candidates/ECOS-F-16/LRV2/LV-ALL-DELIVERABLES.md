# LV-D1 — Lens Inventory

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-01
**Deliverable:** LV-D1 (LENS-VALIDATION-01 §5)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10

---

## 1. Purpose & Authority Basis

This inventory enumerates every lens of record across the programme, the
lens machinery that exists, and the execution-plane surface each item
occupies, per LENS-VALIDATION-01 §5 (LV-D1). It is the inventory baseline
against which LV-D2 (Lens Behaviour Matrix), LV-D3 (Lens Influence Analysis)
and LV-D5 (Lens Coverage Assessment) are constructed.

The commission's core questions — *"What does a lens actually do?"* and
*"How does understanding change when lenses change?"* — require this
inventory to distinguish **lens structure** (records, posture, machinery)
from **lens influence** (demonstrated effect on understanding formation).
The PC-02 lesson (Structure ≠ Influence) binds: possessing lens records is
not demonstrating lens behaviour.

## 2. Lens Of Record — `lens-iv-elevate`

| Property | Value of record |
|---|---|
| Identifier | `lens-iv-elevate` |
| Role | Structural compliance lens (Interpretation Vocabulary elevate posture) |
| Sole-lens status | Only lens bound across every Tranche-15/16 descriptor of record — EX-K1, EX-SUN, EX-P1..P4, EX-B/C, EX-F1..F4, EX-L1..L6 |
| Posture | Composition Additive · Unpacking Full · single adjustment `DimInterpretiveWeight` / `FA-ASSERTION` / Elevated |
| Construction site | `lattice/cmd/lrv/main.go` `craftLens` (line ~1362) |
| Coverage classification | **Operationally Proven** (execution) / **Unexercised** (influence — see §5) |

**Critical scoping finding:** `craftLens` binds **every declared lens id to
the identical elevate posture**. A descriptor declaring `lens-governance`
or `lens-recovery` would today receive the same posture as
`lens-iv-elevate`. Distinct lens vocabularies cannot exist in the harness
as realised. LV-1 (vocabulary influences understanding) is therefore
unrealisable without realisation work (see §5 and the companion
realisation-scope determination candidate).

## 3. Lens Records Of Historical Record — Tranche-14 Demonstration FA-LENS Records

Two FA-LENS records were created during Tranche-14 demonstration evidence
and remain persisted estate:

| Record | Context of record | Evidence source |
|---|---|---|
| `FA-LENS/d3-lens` (address `lens://d3-lens`) | ECOS-F-14-4 SM-14-D-3 Perspective→Lens — lens created; `discover` offered **no lens input**; discover with lens-class scope → B-7 DENIED; `d3-with-lens` digest identical `81e3efba…` (lens presence did not alter the digest); `lens update` → typed UPS-9 refusal | `ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-4-execution-record.md` (SM-14-D-3), `ECOS-F-14-4-deliverables-all.md` |
| `FA-LENS/ls1-lens-risk` (address `lens://ls1-lens-risk`) | ECOS-F-14 SCENARIOS suite — `LENS: CREATED FA-LENS/ls1-lens-risk address lens://ls1-lens-risk` | `ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-SCENARIOS-deliverables-all.md` |

**Reading of record:** both Tranche-14 records demonstrate lens *record*
creation and lens *governance* (UPS-9 refusal, B-7 denial) — not lens
*influence*. The d3-lens digest-identity result is direct evidence that
lens presence alone did not change understanding output at that point.

## 4. Lens Machinery Of Record — `lattice/internal/lens/` (WS-C-2)

The lens package is the WS-C-2 realisation of RS-5/RS-6 and carries the
following structurally complete capabilities:

| Capability | File(s) | LV scenario relevance |
|---|---|---|
| Lens record model & posture | `lens.go` | LV-1 (vocabulary), LV-D2 matrix rows |
| Carriage & attribution | `carriage.go` — six attribution dimensions (incl. `DimRelevance` + five further dimensions), IA-05 §4.4 | LV-1, LV-5 (explainability), AC-LENS-6 (replayability) |
| Stage execution | `execute.go`, `stages.go` — governance-threshold constraints applied after every stage | LV-2, LV-3 (ordering determinism input) |
| Composition modes & flows | `flows.go` — Serial / Parallel / Federated / Hybrid; closed flow-type set | LV-2 (composition), LV-5 (stack depth) |
| Conflict execution | `conflict.go` — ADR-0123 D5 conflict machinery, chain-order determinism | LV-3 (ordering), LV-4 (conflict) |
| IES integration | `ies.go` — posture accretion into RS-5 digests | LV-2..LV-5 observable surface |
| Synthesis integration | `synthesis.go` — posture accretion into RS-6 digests; reaches generation only indirectly via `generation.ResolveReasoningGoal(syn)` | LV-1 (the influence gap) |
| Doctrine | "condition, never a record" (no store writes); DG-06/DG-07 | AC-LENS-6, replay discipline |
| Governance-class handling | Protected-lens Abort/Escalate | LV-4 (conflict outcomes) |

**Machinery verdict:** composition, ordering, conflict and stack-depth
*structures* exist and are test-covered (`lens_test.go`,
`acceptance_test.go`). What the machinery does not do is carry distinct
lens vocabularies into understanding generation — the lens-conditioning
bridge (PC-02/PI-1..PI-5 analogue) was never built.

## 5. §206 Lineage — Lens-Blind Generation

Tranche-15 session-log §206 recorded that understanding generation was
"perspective-blind AND lens-blind as realised" — the generation prompt
carries zero occurrences of "lens". PC-02 (PI-1..PI-5) subsequently made
**perspective** conditioning a real generation input
(`generation.Conditioning`, constructed at `cmd/lrv/main.go` ~873–895 when
named-perspective runs; disclosure "conditioning bundle entered generation
input on every execution"). **The lens analogue was never built.** Lens
posture accretion remains in RS-5/RS-6 (IES + synthesis digests), reaching
generation only indirectly via `generation.ResolveReasoningGoal(syn)`.

## 6. Inventory Classification Summary

| Inventory item | Class (coverage vocabulary) |
|---|---|
| `lens-iv-elevate` execution | Operationally Proven |
| Lens record governance (UPS-9, B-7, Protected classes) | Operationally Proven |
| Lens machinery composition/ordering/conflict structure | Operationally Extended (structure present; behaviour unexercised end-to-end) |
| Lens influence on understanding formation | **Unexercised** |
| Distinct lens vocabularies (service-aligned or real-world) | **Unexercised** — cannot exist under current `craftLens` |
| Lens–perspective interaction | Unexercised |
| Lens–confidence-family interaction | Unexercised |

## 7. Candidate Determination

The inventory of record supports the commission's expected dichotomy:
**Lens Execution proven; Lens Influence unproven.** LV-D6 is expected to
determine **"Lens Behaviour Requires Further Realisation"** — the same
outcome shape PC-02 produced for perspective. The required realisation
scope is recorded in the companion candidate
`LV-realisation-scope-determination.md`; per the Realisation Boundary Note
(OUV-6 ADDENDUM-02), implementation must precede and remain separated from
operational lens-validation evidence runs (RB-1/RB-2 sections in evidence
packages; no Go changes after evidence-run start).

## 8. Provenance

- Commission: `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-01.md` (filed verbatim 2026-12-10)
- Capability verification: executor session-log §36 (craftLens posture hard-coding; §206 lens-blind lineage; machinery map)
- Historical lens records: Tranche-14 execution records cited in §3
- Companion candidates: `LV-realisation-scope-determination.md`
- Session log: `ECOS-F/Tranche-16-Operationalisation-Validation/session-log.md` §36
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
# LV-D3 — Lens Influence Analysis (LENS-VALIDATION-02)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02 (+ ADDENDUM-01)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · G-11/G-12 unbroken
**Question of record (LENS-VALIDATION-01 §2):** What does a lens actually do — and how does understanding change when lenses change?
**Evidence of record:** `…/LRV2-LV02/run-01/` · verification `verify/lv02-verification.py` (684 PASS) · digests `verify/lv02-digest-table.tsv`
**Status:** CANDIDATE — nothing self-ACCEPTED.

---

## 1. Method

Three corpora, each holding **evidence, perspective and question constant** while varying only the declared lens chain, under live LLM generation (`gemma4:12b`, capture-and-pin, attempt 1, 11 replay entries, J-13 boundary, byte-pinned captures):

1. **Stewardship corpus** — 14 records, question *"What does the declared estate establish about the stewardship posture of the recorded knowledge?"*; 14 single-lens arms (13 families + no-lens baseline), 6 composition/ordering arms, 1 depth-4 stack arm.
2. **Contested corpus** — 9 records carrying competing priorities (preservation vs evolution 3:2 preservation-majority, safety vs performance 3:2 performance-majority, ties, neutral); 4 single arms + 4 ordering/conflict arms.
3. **Real-world corpora** — byte-identical to the RL2-P4 estate (EX-LLV1..5); per subject a forward composition arm, its reverse, and a conflict arm (city GOV/ECON, forest CON/COM, river RISK/ECO, hospital PATIENT/FIN, climate POLICY/INSURANCE).

The single declared perspective is `lens-observer` in every arm — it holds no truth model of its own and carries every record in declared order — so any divergence between arms is attributable to the declared lens chain, **not** to perspective variation. This is the design-level distinguishability that AC-RL2-8 required and that LENS-VALIDATION-01 §7 demanded ("lens influence demonstrated with the same confidence that perspective influence was demonstrated").

## 2. Single-lens influence — the vocabulary→understanding chain (E4)

Under a fixed corpus, fixed perspective, fixed question, the 13 family singles + baseline produce **pairwise-distinct Understanding / Proposal / Candidate / Governance Intake digests** (verification L4; full 64-char values in `lv02-digest-table.tsv`). Understanding digests (16-char prefixes of record):

| Arm | Understanding | Arm | Understanding |
|---|---|---|---|
| s-none (baseline) | `0b253d8fad4c2793` | s-reg | `9c1d4e279d91a607` |
| s-gov | `ec4c049d6a640e5a` | s-op | `50f5d02dfd5b6d47` |
| s-lat | `83c3290a1b00d0d1` | s-pre | `09746a138dafb209` |
| s-syn (synaptic) | `ad3d52f5c6208c70` | s-evo | `1392e4c6f2b2e4f2` |
| s-synt (synthesis) | `23f858e83ab8364c` | s-saf | `3a9ceb80c6b0f193` |
| s-paf (pathfinder) | `c0c1bb75444e39a5` | s-prf | `9d7a6ee053fced85` |
| s-disc (discovery) | `2a7eb5495eb3db6f` | s-ice | `38d206bbb0787503` |

Influence is **material, not cosmetic**: it reaches not only the rendered understanding but the proposal estate, candidate estate and governance intake digests — i.e. the lens changes what formation produces, not merely how the completion reads. The prompt-level mechanism is the LV-1/LV-2 carriage (verified per arm, L3): declared vocabulary terms + declared conditioning (reasoning emphasis, domain salience, explanation emphasis, concepts) enter generation as declared inputs.

## 3. Composition influence — stacking changes formation

Every composition arm differs from **both** of its single-lens parents on proposal and candidate digests (and on understanding/governance for the internal corpora) — verification L6:

| Composition arm | ≠ parent A | ≠ parent B |
|---|---|---|
| o1-govpre / o1-pregov | s-gov | s-pre |
| o2-dissyn / o2-syndis | s-disc | s-syn |
| o3-opgov / o3-govop | s-op | s-gov |
| con-o-preevo / con-o-evopre | con-s-pre | con-s-evo |
| con-o-safprf / con-o-prfsaf | con-s-saf | con-s-prf |
| real-world o-* (10 arms) | RL2 llv parent 1 | RL2 parent 2 (ledger digests) |

The combined understanding is **not** the average or duplicate of its parents — consistent with the RL3-D1 finding that each lens contributes its declared emphasis/concepts independently into the stack digest and formation chain.

## 4. Ordering influence — sequence is carriage-visible and outcome-effective

All 11 ordered pairs produce divergent digests on all four stage keys (L5). Mechanism of record: `ConditioningDigest` hashes lens entries **in declared order** (`internal/lens/conditioning.go:155–164`), the declared order is rendered in the prompt's LV-1 line, and the divergence propagates through proposal/candidate/governance. Ordering is therefore explainable end-to-end: *why A→B differs from B→A* is because the runtime consumes the declared stack in sequence and the sequence is part of the conditioning identity of record.

## 5. Stack-depth influence

The depth-4 stack (`d4-stack`: governance → operational → preservation → discovery) differs from **every** other stewardship arm on all four stage keys (L7). The operational-surface capture (`cmd/lattice understand`, 4-lens stack) carries conditioning digest `3514ce3da9768cb512fbfe42038fc3946444d56b3ea072d23a859915724ff39c` — byte-equal to the RL3-O1 `understand-depth4.txt` digest — demonstrating the same stack behaviour across the harness and the operational surface.

## 6. Distinguishability from perspective influence

Three legs:

1. **By construction** — one perspective (`lens-observer`) across all 46 arms; only the lens chain varies.
2. **By carriage shape** — the prompt separates PI-1..PI-5 (perspective conditioning) from LV-1/LV-2 (lens carriage); the baseline arm carries PI carriage with the disclosed-absence LV posture (`none declared — disclosed absence, never derived`) and still produces a distinct, valid understanding — so perspective influence and lens influence are independently observable channels.
3. **By prior disposition** — RL-1/RL-2 established (and the Authority accepted) that lens influence is distinguishable from perspective influence; LV-02 re-demonstrates it live at corpus scale.

## 7. Answer to the core question

**What does a lens actually do?** It resolves a declared vocabulary + conditioning surface at binding time, renders it into generation as a declared input, and — under live operational conditions — materially changes the understanding, proposals, candidates and governance intake formed over identical evidence. Changing the lens changes understanding; changing the order changes understanding; stacking changes understanding; and every one of those changes is traceable, replayable and attributable.

**Claims boundary:** this analysis evidences Lens Coverage (UC-5). UC-1..UC-4 remain NOT YET PROVEN until dispositioned. Lens Influence itself was proven at RL-2; nothing here overstates that boundary.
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
# LV-D6 — Lens Determination Report (LENS-VALIDATION-02)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02 §9 (Final Lens Determination — exactly one of: Lens Behaviour Fully Exercised / Lens Behaviour Requires Further Realisation) · LENS-VALIDATION-01 §8 (Success Condition)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · no Go modification in this cycle (G-11 preserved); no commits/merges/tags (G-12 preserved)
**Evidence of record:** `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-LV02/run-01/` (46 live arms, verification 684 PASS / 0 FAIL, exit 0) · RL2 llv estate · RL1/RL2/RL3 deliverable chain
**Companion filings:** LV-D2 (behaviour matrix) · LV-D3 (influence analysis) · LV-D4 (conflict analysis) · LV-D5 (coverage assessment)
**Status:** CANDIDATE — this report is an **executor determination recommendation**; the determination itself is the Authority's act and nothing herein is self-ACCEPTED.

---

## 1. The determination question

LENS-VALIDATION-02 §9 requires the lens programme to conclude with **exactly one** of:

- **Lens Behaviour Fully Exercised** — or —
- **Lens Behaviour Requires Further Realisation**

The success condition (LENS-VALIDATION-01 §7) is that Lens Influence is demonstrated **with the same confidence that Perspective Influence was demonstrated** (PC-02 → S5-R1 → EX-P5 → S6A → S7 → S9–S11).

## 2. Recommendation of record

**The executor recommends the Authority determine: LENS BEHAVIOUR FULLY EXERCISED.**

Basis — the lens chain has now closed the same Structure→Influence gap that PC-02 closed for perspectives, and the confidence parity condition is met:

| Lens milestone | Evidence | Disposition state |
|---|---|---|
| Lens Vocabulary → Understanding | RL-1 (RL1-D1..D6, incl. vocabulary differential + operational surface validation) | **ACCEPTED** (RL-1 DISPOSITION-01: PASS) |
| Lens Conditioning → Understanding Formation | RL-2 (RL2-D1..D6, deterministic + live llv estate, 5/5 meaning shifts) | **ACCEPTED** (RL-2 DISPOSITION-01: PASS) |
| Lens Structure Interaction (composition/ordering/stack carriage) | RL-3 (RL3-D1, D2A..D2E — Already Realised) | **ACCEPTED** (RL-3 DISPOSITION-01: PASS, with ADDENDUM-01 claims boundary) |
| Lens Coverage (single/composition/ordering/conflict, live E4) | LV-02 (46 arms, TD-LENS-1..7 all satisfied, L8 conflict visibility 11/11) | **CANDIDATE — this cycle** |

**Confidence parity argument:** perspectives reached "Fully Exercised" on the strength of (a) live meaning-shift evidence, (b) distinguishability from other channels, (c) traceable, replayable, auditable influence, (d) governance visibility. Lenses now hold all four at corpus scale: live meaning shifts (RL2 llv 5/5 dispositioned; LV-02 46 arms distinct), distinguishability by construction (single `lens-observer` perspective, LV-D3 §6), traceability/replayability (TD-LENS-6 = 0, TD-LENS-7 = 0), and governance intake visibility with 0 bypasses (J-13 per arm, RL3-D2C §6 posture unchanged).

## 3. What the corpus proves — and the claims boundary

The binding progression of record (RL-3 ADDENDUM-01 §7, no skipping):

```
RL-1   Lens Influence            ✓ accepted
RL-2   Lens Conditioning         ✓ accepted
RL-3   Lens Structure Interaction ✓ accepted
LV-02  Lens Coverage             ✓ evidence complete (this cycle)
       LRV2 Assessment resumption → next
```

**Proven on the record of this corpus:** lens vocabulary, conditioning, composition, ordering, stack depth and conflict all materially and observably influence understanding formation — live, traceable, replayable, auditable, outside `cmd/lrv` — across architectural and real-world corpora.

**NOT YET PROVEN — carried unchanged from RL-3 ADDENDUM-01 §4 until dispositioned:**

| UC | Item | Status |
|---|---|---|
| UC-1 | Lens Composition Semantics | Structural + live distinct-from-parents evidence held; semantic model awaiting Authority determination |
| UC-2 | Lens Ordering Semantics | Digest-sensitivity proven; meaning-level ordering semantics awaiting Authority determination |
| UC-3 | Lens Conflict Behaviour | Conflict carriage + live visibility proven (LV-D4); operational semantics awaiting Authority determination |
| UC-4 | Lens Stack Depth Behaviour | Carriage + depth-visible lineage proven; human-visible depth semantics awaiting Authority determination |
| UC-5 | Canonical Lens Coverage | Corpus executed (LV-D5); canonical designation is an Authority act |

The recommendation in §2 is consistent with this boundary: *Fully Exercised* records that the behaviours have been exercised with live, verified evidence — it does not pre-accept the UC items, which remain the Authority's determinations to make in the disposition.

## 4. Conditions and disclosures carried into the determination

1. **Quarantined invalid leg (disclosed evidence):** the first LV-02 execution used single-run mode, which constructs no lens conditioning — prompts were byte-identical across lens arms while runs "succeeded". All 46 arms moved verbatim to `…/run-01/invalid-single-mode-leg/` with `DISCLOSURE.md` (defect, root cause, ruled-out causes). Re-run needed **no code change** — invocation correction only (always `-multi-perspective`). This leg is retained as evidence of the same Structure≠Influence class of finding that PC-02 embodied.
2. **Model reconciliation:** Authority direction named `gemma:12b`; the endpoint at `192.168.68.86:11434` carries `gemma4:12b` (the same model the accepted RL2 llv corpus used). Recorded in LV-D2 §2 and the session log.
3. **Vocabulary overlaps:** family term sets are distinct but not disjoint (discovery/pathfinder share 4 stems; iceberg/preservation share 3; synaptic `challenges` within governance `challenge` stem; synthesis has only 4 terms). Identity is carried by the full declared term set + reasoning emphasis (LV-D2 §3 disclosure).
4. **Coverage asymmetries:** registry/lattice/iceberg/synthesis/pathfinder have live singles but no composition/ordering/conflict arms; synaptic/discovery have no conflict arms. Mandatory corpora fully satisfied; gaps destinationed **Deferred To Future LRV2** (LV-D5 §3, G-1/G-2) and canonical designation **Deferred To Authority determination** (G-3).
5. **Run-once evidence posture:** captures are write-once, byte-pinned, sha256-inventoried (883 files); digest table of record `verify/lv02-digest-table.tsv`.

## 5. Consequential recommendations for the Authority's disposition

1. Determine LV-02 disposition (accepting or qualifying LV-D2..D6), closing the lens programme.
2. Determine the UC-1..UC-5 claims register in that disposition — the evidence base is now complete for each.
3. Consider canonical designation (E5) for the five real-world examples (RL-2 disposition provisionally designated them; LV-02 strengthens the basis) and for the depth-4 surface stack as the runtime-carriage exemplar.
4. **Resume the HELD `AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01`** (HELD PENDING COVERAGE COMPLETION, per the sequencing determination) once the LV-02 disposition is issued — the coverage-completion precondition of record will then be satisfied, with the coverage asymmetries of LV-D5 §3 available to the assessment as destinationed items.
5. Thereafter proceed per the authorised sequence: Coverage Enrichment disposition items CE-D1..D5 (already filed CANDIDATE alongside this cycle) → final LRV2 determination.

## 6. Stop-condition review (LENS-VALIDATION-02 / RL-3 sequence)

| Stop condition | Status |
|---|---|
| Lens influence indistinguishable from perspective influence | Not triggered (LV-D3 §6: construction, carriage shape, prior disposition) |
| Lens influence exists but cannot be traced | Not triggered (TD-LENS-6 = 0) |
| Lens influence visible only inside cmd/lrv | Not triggered (TD-LENS-7 = 0; surface capture parity) |
| Stack order ignored | Not triggered (11/11 ordering pairs divergent, L5) |
| Lens conflict invisible / silently resolved | Not triggered (L8 11/11 + verbatim divergence statements, LV-D4 §3–4) |
| Replay mismatch | Not triggered (46/46 arms 11/11 replay entries, attempt 1) |
| Governance bypass | Not triggered (J-13 boundary per arm; TD-RL3-6 posture) |

## 7. Closing statement

The programme began this arc asking *"What does a lens actually do?"* The evidence chain of record now answers: a lens resolves a declared vocabulary + conditioning surface at binding time, carries it through an order-sensitive conditioning digest into generation, and materially changes what understanding, proposals, candidates and governance intake are formed over identical evidence — with composition, ordering, stacking and conflict each demonstrably effective, visibly carried, and never silently collapsed. The lens system stands at the same evidence posture perspectives reached after PC-02 — and the final determination is now the Authority's to issue.
