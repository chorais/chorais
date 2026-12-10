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
