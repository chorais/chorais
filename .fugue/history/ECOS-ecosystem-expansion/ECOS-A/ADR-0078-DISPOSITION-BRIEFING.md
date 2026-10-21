# ADR-0078 Disposition Briefing — Authority Checkpoint (ECOS-A)

**Status of this artefact:** AUTHORITY-PREPARATION BRIEFING — decides nothing, ratifies nothing, modifies no ADR. Prepared 2026-10-16 under the authority directive of figurativelycthulhu (Tech Lead): *"Prepare an ADR-0078 disposition briefing for authority. Treat ADR-0078 as the next authority checkpoint."* Implementation hold (W-4) remains in force throughout; no implementation work is undertaken by or after this briefing until the ADR-0078 decision **and** hold review are completed.

**Programme:** ECOS-ecosystem-expansion · **Tranche:** ECOS-A (Stage & Action Semantics Unification) · **DECOR anchor:** DECOR-ECOS.1 · **Baseline:** converged architecture (AO-1–AO-5, ratified 2026-10-16)

**Primary sources:** `WU3-ADR-0078-RATIFICATION-PACKAGE.md` (this directory; §9 checklist, §10 governing answer, §11 proposed text, §12 open items) · `WU3-AUTHORITY-REEVALUATION.md` §9.3, §10, §11 · `docs/adr/0078-effective-ir-v2.md` (as-found) · `docs/adr/ADR-0094-unified-stage-action-semantic-contract.md` (filed 2026-10-15)

---

## 1. Executive Summary

**The decision before authority:** the disposition of **ADR-0078 — EffectiveIR v2 Semantic Contract** (`docs/adr/0078-effective-ir-v2.md`, status **Proposed**, 2026-05-31), the last unresolved item in the ADR-0094 → ADR-0078 → implementation sequencing (AD-4). Specifically:

1. **Ratification posture** — **Posture A** (ratify now, conditioned on C1–C5) or **Posture B** (defer ratification until implementation evidences C1–C4).
2. **Package §12 open items 2–4** — digest terminal posture; legacy-merger defect register entry; fabricated-default provenance approach.

**The governing question** (authority, W-3): *"Can ADR-0078 be ratified without semantic loss relative to the canonical contract established by ADR-0094?"* — answered by the WU-3 ratification package §10: **as the v2 surface stands today, NO** (three loss classes, vocabulary forks, destroyed merge evidence, post-erasure digests); **conditionally YES** iff the ratification text binds the five conditions C1–C5 as obligations on implementation (§10; none requires implementation to begin — they are design-binding requirements, matching the ADR-0094 precedent of acceptance with recorded open implementation preconditions).

**Package recommendation:** Posture A (ratification package §12 item 1 — "recommended; matches ADR-0094 precedent, keeps one convergence ladder"). The recommendation is reproduced faithfully; **the decision is reserved to authority** and this briefing takes no position beyond surfacing it.

**What the disposition does not do:** it does not modify any ADR (the §11 text is applied only through the approval gate), does not promote `pipeline_v2` or any v2 code (clause 3 of the proposed text keeps the G2 posture and `chord/ir/types.py` authority until C1–C4 are evidenced), does not itself lift the implementation hold (the **W-3 hold Lift/Extend decision is the following authority act**, whose recorded exit condition completes at this checkpoint), and does not close ECOS-A.

---

## 2. The Decision Object — ADR-0078 As-Found

| Fact | Evidence |
|---|---|
| ADR-0078 establishes the **EffectiveIR v2 semantic contract**: canonical node family, metadata/persona/capability/distributed/determinism/error envelopes, deterministic projection/ordering/identity/digest/replay-equivalence rules, projection invariants | `docs/adr/0078-effective-ir-v2.md` §Decision |
| Status **Proposed (Path B B2.3 Design)**, dated 2026-05-31; design-only; "Implementation is deferred to subsequent B2 tranches" | same, Status line + §Implementation Follow-on |
| A **B2.4 compiler-only implementation record** exists in the ADR (modules under `chord/pipeline_v2/`; B2.4.1 fix-forward) | same, §B2.4 Implementation Record / §B2.4.1 |
| Post-WU-3A–3E reality: that implementation is **dormant** (no production execution consumers), **materially lossy** vs `chord/ir/types.py` (G2 authority), broken at canonical-scena input; the executed spine is v1 with assimilated v2 concept families | WU-3A F1–F5; WU-3D; `POST-CONVERGENCE-PIPELINE-MAP.md` |
| ADR-0094 (Unified Stage & Action Semantic Contract) **filed and accepted 2026-10-15**; Open Item 2 ruled: retain provider *stage category*, never promote provider *invocation kind* | package §2.1; authority rulings of 2026-10-15 |

**Position in the authority chain (AO-1, AD-4):** ADR-0094 (filed) → **ADR-0078 disposition (this checkpoint)** → implementation (held). G2 holds `pipeline_v2` non-authoritative until ratification completes; `chord/ir/types.py` remains the semantic authority throughout (package §2.2).

---

## 3. Governing Question — Package Answer (§10, faithfully abridged)

- **As-found: NO.** Ratifying the v2 surface as-is would ratify semantic loss and contradict ADR-0094. Loss classes (§3.7): type-erasure of every `dict[str, ValueIR]` surface; **36 field drops across the matrix** (raising fidelity G.2.x, determinism metadata ORD/TS, concurrency G.3/J.3/ORD-13–16, replay RPL, merge evidence H.3.3, CDC scoring SC, stage category 4B.4); vocabulary forks (§4 — enforcement over-strict `{tool, memory}`, projection expects never-emitted `provider`, transition mapping unapplied, predicates unclosed).
- **Conditionally: YES** — iff the ratification text binds as conditions: **(i)** the lossless v2 type model with hashed-projection records as the only sanctioned dropping mechanism (§8); **(ii)** vocabulary convergence to the ADR-0094 closed sets (§4); **(iii)** documented L1-level merge reliance with merge-evidence preservation (§5); **(iv)** the L1-provenance digest posture including predicate+priority in the transition vector (§7); **(v)** the G4 raising exclusions recorded as explicit non-goals (§6). "None of these conditions require implementation to *begin*" (§10).

---

## 4. Ratification Requirements Checklist (§9, reproduced)

| # | Requirement | As-found | Resolution path | Status |
|---|---|---|---|---|
| 1 | Losslessness | **NOT MET** — 3 loss classes (§3.7) | §8 type model | **Ratification precondition** |
| 2 | Vocabulary convergence | **NOT MET** — A1 fork + over-strict enforcement; mapping unapplied; `target_stage_id` divergence | §4 | **Ratification precondition** |
| 3 | Merge capability | **MET WITH CONDITIONS** — v2 module empty; legacy L1 merger sole path | §5 documented reliance + evidence preservation + defect recording | Condition binds in ratification text |
| 4 | Round-trip evidence | **MET (governance-material)** — matrix produced, aligned to Batch M draft (§6); raising fixes excluded per G4 | Test obligations deferred to implementation WUs | Partial — tests are implementation |
| 5 | Digest surfaces | **NOT MET** — post-erasure digests; predicate-omitting transition vector; names-only ordering digest | §7 posture | **Ratification precondition** |
| 6 | Status transition Proposed → Ratified | Pending | §11 proposed text via approval gate | **The gate itself** |

---

## 5. Proposed Conditioned Ratification Text (§11 — for the approval gate, not applied)

```text
ADR-0078 — Status: PROPOSED → RATIFIED (conditioned)
Amendment of 2026-10-15 (ECOS-A WU-3, authority gate):

1. ADR-0078 is RATIFIED as the EffectiveIR v2 semantic contract, as the L2/L3
   projection-and-envelope layer CONSUMING ADR-0094 (Unified Stage & Action
   Semantic Contract, filed 2026-10-15). It does not supersede ADR-0094,
   ADR-0074, or ADR-0077.

2. Ratification conditions (binding on all implementation WUs; drawn from the
   ECOS-A WU-3 ratification package, .fugue/history/ECOS-ecosystem-expansion/
   ECOS-A/WU3-ADR-0078-RATIFICATION-PACKAGE.md):
   C1. Lossless v2 type model — every L1 field carried, or an explicit hashed
       projection record per dropped field; no silent dropping (X1).
   C2. Vocabulary convergence — invocation kinds {tool, persona, cluster,
       memory, custom} (G3; provider stays binding material); transition
       mapping applied at L2 exactly once; predicates closed to
       {always, conditional, error} at L3; target_stage naming converges.
   C3. Merge reliance recorded — fragment merge remains L1-authoritative
       (chord/lowering/scena_merge.py); merge evidence (merge_report,
       conflicts, inheritance_traces, origins) preserved into L2.
   C4. Digest posture — digests over L1-authoritative forms; transition
       vector carries predicate + priority; ordering digest hashes the
       authored-order derivation.
   C5. Raising-fidelity fixes excluded per G4 (A7/A8/X3 remain future
       authority events); XM-8 pins and HITL-3 sentinel untouched.

3. Until conditions C1–C4 are evidenced by implementation, pipeline_v2 remains
   non-authoritative for contract purposes (G2 posture continues), and
   chord/ir/types.py remains the semantic authority.

4. No Path A surfaces modified by ratification itself; implementation follows
   the ECOS hold-and-lift process.
```

---

## 6. Posture A vs Posture B

**Posture A — ratify now as conditioned (§11 text).** Implementation follows under the ECOS hold-and-lift process; G2 continuity and `chord/ir/types.py` authority are written into the ratification text itself (clause 3).

**Posture B — defer ratification until implementation evidences C1–C4.** `chord/ir/types.py` remains sole semantic authority by default; the conditioned text is not yet entered into the ADR record; ratification completes only after implementation produces the evidence.

| Dimension | Posture A (ratify conditioned) | Posture B (defer) |
|---|---|---|
| Semantic authority | Single explicit chain: ADR-0094 → ADR-0078 (conditioned) → implementation evidence; `chord/ir/types.py` authority preserved by clause 3 until C1–C4 evidenced | `chord/ir/types.py` sole authority; ADR-0078 remains an open `Proposed` design baseline |
| G2 / canonicality ambiguity | The ADR-0078 leg of the layered-canonicality problem (WU-3B F3) is **resolved by explicit conditioned text** — no more implicit layering | Ambiguity persists by design until post-implementation ratification — the exact unresolved-record pattern WU-3B diagnosed |
| Governance precedent | Matches ADR-0094 (accepted 2026-10-15 with open implementation preconditions recorded in Consequences) | No repository precedent for evidence-first ratification of a lane-scoped design ADR |
| Convergence ladder | One ladder: ratify → implement → evidence → v2 forms become authoritative where applicable | Two-step: implement toward unratified conditions → then ratify; conditions risk drifting from implementation reality if ratified after the fact |
| Hold interplay | Disposition completes the hold exit condition's third leg ("reviewed/dispositioned") → the **W-3 Lift/Extend decision** can be taken immediately after | The disposition decision itself also completes the third leg (a decision to defer is a disposition) → Lift/Extend equally available; implementation would proceed toward C1–C4 evidence under G2 |
| Implementation target | Implementation WUs work against **ratified binding conditions** (C1–C5) | Implementation WUs work toward conditions that are design targets only until ratification |
| Risk | If implementation later proves a condition infeasible, an **amendment event** is required (C1's hashed-projection-record mechanism is already the sanctioned fallback, §8.2) | Prolonged open checkpoint; the conditioned text loses binding force during implementation; risk of conditions eroding silently before ratification |
| Effect on dormant v2 code | None — clause 3 keeps it non-authoritative; clause 4 modifies no Path A surface; retirement candidates remain FC-6/E6 | None — identical |
| Relevant converged-baseline note (AO-4) | The assimilated lossless `state_transition.py` (predicate + priority carried; deliberately unwired "until the ADR-0078/WU-2 contract decisions wire it" — re-evaluation §10) is the first candidate surface whose wiring a ratified C1–C4 contract would govern | Same wiring decision waits on post-implementation ratification |

**Package recommendation (reproduced, not adopted):** Posture A — "matches ADR-0094 precedent, keeps one convergence ladder" (§12 item 1). **Decision reserved to authority.**

---

## 7. Package §12 Open Items 2–4 — Disposition Options

**Item 2 — Digest terminal posture.**
- **(b) v2-erasure-free carriers, then digest-over-v2** *(package-recommended, §7)*: once C1's typed carriers land, digests over v2 forms coincide with L1-authoritative digests — a single definition surface (ADR-0094 consequence). No dual-digest maintenance.
- **(a) dual L1 digests during the adapter period** (`*_l1` over the L1 typed form): provides L1-authoritative digests earlier, at the cost of two digest families, added complexity, and drift risk during the adapter window.
- Interaction: under Posture A, C4 binds the posture and item 2 selects the mechanism; under Posture B the selection defers with ratification.

**Item 3 — Legacy-merger in-place-mutation defect** (`chord/lowering/scena_merge.py:201, 226–233` — shallow base copy mutates the last fragment's `metadata`/`providers`/`memory`/`safety` in place; duplicated `merge_report` block `:211–222` cosmetic; duplicate-name last-wins undocumented, `:195`).
- **Option:** confirm it enters the **implementation WU register** (remediation is implementation work — held), not a separate disposition. Merge remains L1-authoritative under C3 either way.

**Item 4 — Fabricated-default provenance** (§8.4 — the DA envelope defaults for persona/capability/distributed/determinism must record authored-absence so replay evidence can distinguish authored from synthesised values).
- **(i) `derived: true` marker** on the defaulted envelope fields *(package-proposed)*; or
- **(ii) hashed projection records** per §8.2 for the defaulted fields (uniform with the C1 fallback mechanism).
- Under Posture A the choice binds at ratification; under Posture B it defers.

---

## 8. Companion Decisions Available at This Checkpoint

These ride with the ADR-0078/convergence record-level acts (WU-3 re-evaluation §9.3 item 3; register §E E5). Each is optional at this checkpoint and reserved to authority:

1. **Providers-dialect decision** (WU-3A Q1 / WU-3B Q1) — whether `provider`-bearing scena input to the v2 compile boundary is first-class invocation semantics (rejected by G3's ruling), expansion-time metadata, or routing/binding material. **Gates the compile-input repair design** — the natural companion ruling, since C2 fixes the kind vocabulary and G3 + ADR-0094 Open Item 2 already constrain the answer space.
2. **FC-5 — ADR-0074 status housekeeping** — `Proposed` since 2026-05-31 yet load-bearing twice (G1 contract anchor; ADR-0094 spine). May ride with this disposition as record housekeeping.
3. **Following act — W-3 hold Lift/Extend.** Exit-condition state: ADR-0094 FILED ✓ · ADR-0078 package prepared ✓ · **ADR-0078 reviewed/dispositioned — completes at this checkpoint** → the explicit Lift/Extend decision follows (re-evaluation §9.3 item 2, §11). Per the current directive: **no further implementation until the ADR-0078 decision and hold review are completed.**

---

## 9. Decision Form (for authority)

```text
ADR-0078 DISPOSITION — AUTHORITY RULING (2026-10-__)

1. Ratification posture:  [ ] Posture A — ratify now conditioned on C1–C5 (§11 text via approval gate)
                          [ ] Posture B — defer ratification until implementation evidences C1–C4

2. Digest terminal posture (§12 item 2):
                          [ ] (b) v2-erasure-free carriers, then digest-over-v2 (package-recommended)
                          [ ] (a) dual L1 digests during adapter period

3. Legacy-merger defect (§12 item 3):
                          [ ] Confirmed — enters the implementation WU register (remediation held)

4. Fabricated-default provenance (§12 item 4):
                          [ ] (i)  derived:true marker (package-proposed)
                          [ ] (ii) hashed projection records (uniform with C1 fallback)

5. Companion rulings (optional at this checkpoint):
   Providers-dialect:     [ ] taken at this checkpoint   [ ] deferred (recorded as pending)
   ADR-0074 status (FC-5):[ ] housekeeping taken now    [ ] remains open (E5)

6. Hold review (following act, after 1 is decided):
                          [ ] Lift hold (implementation WUs may be commissioned)
                          [ ] Extend hold (analysis/preparation continues)
```

---

## 10. Explicit Non-Goals of This Briefing

- No ADR modification — the §11 text is proposed material, applied only through the approval gate.
- No code, test, grammar, manifest, or sentinel changes; no v2 promotion; no retirement execution.
- No hold lift — that is the separate following act (§9 of this briefing, item 6).
- No ECOS-A closure; WU-3 is not reopened; ADR-0078 remains the sole active authority item until ruled.

---

## 11. Evidence Register

- `WU3-ADR-0078-RATIFICATION-PACKAGE.md` — §2 authority posture · §3 loss matrix · §4 vocabulary · §5 merge · §6 round-trip alignment · §7 digests · §8 lossless type model · §9 checklist · §10 governing answer · §11 proposed text · §12 open items · §13 constraints.
- `WU3-AUTHORITY-REEVALUATION.md` — §9.3 pending checkpoints · §10 successor baseline · §11 WU-4+ authorisation and hold boundary.
- `docs/adr/0078-effective-ir-v2.md` — as-found status, decision, B2.4/B2.4.1 records.
- `docs/adr/ADR-0094-unified-stage-action-semantic-contract.md` — filed/accepted 2026-10-15; Open Item 2 ruling.
- `DECOR.md` addendum (2026-10-16) — AO-1…AO-5 baseline ratification; ADR-0078 recorded as sole active authority item.
- `programme-debt-register.md` §E — E5 (ADR-0074 housekeeping); §E preamble (ADR-0078 disposition deliberately not a forward concern).
- Authority directives of 2026-10-16 (baseline ratification; WU-4 preparation + ADR-0078 briefing commissioning; implementation gated on ADR-0078 decision + hold review) — `session-log.md`.