# CE-D3 — Canonical Example Expansion Plan (Coverage Enrichment)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-01 §3, §6 (where coverage is weak, create one — and it must simultaneously be a Validation Asset, Teaching Asset, Documentation Asset, Agent Reference Asset); AC-CE-4
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · no Go modification in this cycle (G-11 preserved); no commits/merges/tags (G-12 preserved)
**Inputs of record:** CE-D2 gap register (GAP-1, GAP-2, GAP-5), RTM-3 canonical matrix + CAN acceptance criteria (AC-CAN-1..5), LV-D5/LV-D6 lens corpus of record
**Status:** CANDIDATE — this is an **expansion plan**; execution of any example below is future commissioned work, and canonical designation is an Authority act. Nothing herein is self-ACCEPTED.

---

## 1. Design rules of record (inherited from the accepted CAN discipline)

Every planned example must satisfy the five canonical acceptance criteria precedent (RTM-3 header): explains a core architectural concept · produces materially different outcomes across its varied axis · understandable to a non-implementer · replayable and auditable · pedagogically useful after programme completion. Per commission §6, each must **simultaneously** serve four asset roles — the plan records how, per example.

## 2. Planned examples

### EX-CONF — "Why do the same words carry different confidence?"

| Attribute | Plan |
|---|---|
| Closes | GAP-1 (Confidence Family example layer) |
| Primary question | How does a confidence family shape what an interpretation may assert — without changing the evidence? |
| Base subject | A fixed evidence estate with one assertion whose confidence posture differs by declared confidence family |
| Varied axis | Confidence family only (evidence, perspective, question constant — the same differential discipline as RL2-D4/LV-02) |
| Success condition | Different confidence families produce materially different confidence-posture outcomes, explainable and replayable; independent reviewer can say why |
| Validation asset | Adds the missing differential leg for the CE-D1 Confidence Family row |
| Teaching asset | One-page explainer: families bound assertion posture, they do not rank truths |
| Documentation asset | Closes CE-D1 row 3 from Partial → Fully |
| Agent reference asset | Gives future agents a replayable confidence-family probe estate |

### EX-EXCH — "How does understanding move between services?"

| Attribute | Plan |
|---|---|
| Closes | GAP-2 (Knowledge Exchange example layer) |
| Primary question | What survives, what is attested, and what is re-established when understanding crosses a service boundary (Model-1 Exchange Fabric)? |
| Base subject | A two-service exchange over a small recorded estate (export → transport → import → re-derivation), per the accepted WSF-D4 exchange matrix and OUV-4 evidence |
| Varied axis | Exchange path and exchange posture; stewardship continuity asserted at each hop |
| Success condition | Exchange preserves attribution and lineage across the boundary with every hop visible; a broken or unattested hop is detected, not silently accepted |
| Validation asset | Operational, replayable exchange probe complementing the OUV-4/RTM-LRV2-1 estate |
| Teaching asset | Explains exchange as governed movement, not copy |
| Documentation asset | Closes CE-D1 row 11 from Partial → Fully |
| Agent reference asset | Canonical hop-by-hop walkthrough for future integration authors |

### EX-LENS-101 — "Why does understanding change when the lens changes?" (proposed registration, not new execution)

| Attribute | Plan |
|---|---|
| Closes | GAP-5 (stewardship/lens canonical naming); strengthens GAP-3 |
| Primary question | The pedagogical lens question of record (RL-2 disposition §10): lenses change *meaning*, not wording |
| Base subject | **No new estate required** — composes the already-executed, already-verified evidence: one LV-02 stewardship single pair (s-gov vs s-op), one real-world pair (hospital singles), one ordering pair, one conflict arm — all live E4, digest-anchored in `lv02-digest-table.tsv` |
| Success condition | Already met by the underlying arms (L4/L5/L8); the example is the *naming and narration* of that evidence as a single replayable walkthrough |
| Validation asset | Zero new execution risk — cites only executed arms |
| Teaching asset | The single best "what is a lens?" artefact: same evidence, different lens, different meaning, visible tension |
| Documentation asset | The WS-G lens explainer seed |
| Agent reference asset | Canonical demonstration path for lens behaviour incl. the `-multi-perspective` invocation posture (GAP-7 closure) |

### EX-LLV1..5 registration (pending GAP-3)

The five real-world estates (city/forest/river/hospital/climate) are provisionally designated Canonical Lens Reference Examples by RL-2 DISPOSITION-01 §8, subject to incorporation in LENS-VALIDATION-02 — which has now occurred (LV-D2 §4). This plan recommends the LV-02 disposition complete the incorporation so the Authority may finalize designation. No new execution required.

## 3. Execution posture for future work

- Every new execution (EX-CONF, EX-EXCH) follows the of-record transport posture (ollama `http://192.168.68.86:11434`, `gemma4:12b`, capture-and-pin, canary-first verification that lens/conditioning carriage is present before batching) and the differential discipline (vary one declared axis only).
- Every new estate lands in `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/` with its own run directory, digest table, and verification script — the LV-02 pattern of record.
- G-11/G-12: any example requiring runtime change must complete → verify → record **before** being exercised (RL-3 ADDENDUM-01 §2). EX-CONF/EX-EXCH are designed to require **no** runtime change (declared-record exercise only).

## 4. Sequencing

1. LV-02 disposition (incorporates EX-LLV1..5; enables GAP-3 closure).
2. EX-LENS-101 registration — zero-execution, immediate.
3. EX-CONF then EX-EXCH — commissioned execution, closing the final two Partial rows of CE-D1.
4. Post-closure: CE-D1 matrix refresh recording rows 3 and 11 as Fully Exercised.
