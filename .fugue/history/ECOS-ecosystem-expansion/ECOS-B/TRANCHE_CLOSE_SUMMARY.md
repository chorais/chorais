# ECOS-B — Lowering Pipeline Unification

## What Was Intended

ECOS-B was authorised — deliberately — **not** to unify a lowering pipeline, but to find out whether one needed unifying. Under the approved-with-amendments charter (B-1…B-8, binding as rulings B-R1…B-R8), the tranche's mandate was to classify the lowering estate on evidence: determine what "One Lowering Pipeline" actually requires under programme outcome O2, answer BQ-1 (is O2 fundamentally an authority problem or an implementation problem?) before commissioning any implementation, and classify the inherited candidate streams C-1/C-2/C-3 as potential outcomes rather than assumed work. It was also the designated live validation tranche for two methodology amendments: FM-M1 (executive summaries) and FM-M2 (canonical work-item identifiers).

## What Was Delivered

- **The discovery-first census** (ECOS-B:1–4): mandate confirmation; lowering-authority inventory; lowering-path census (executed vs dormant separated); lowering-ownership census — all read-only, zero code changes.
- **The ratified O2 interpretation** (ECOS-B:5): "One Lowering Pipeline" = one authoritative lowering chain, inside one authority directory (`chord/lowering/`), shipped in one distribution (`chorus-runtime`), under one uncontested ownership model — deterministic and round-tripable (both evidenced), with per-surface provenance preserved (the one clause with a genuine, bounded gap). The two-surface ingestion model (P-1 Chord-source compilation; P-2 scena-payload registry lifecycle) was recorded rather than unified — P-2 performs no Chord lowering.
- **The BQ-1 answer**: E — a combination, dominated by D (already materially satisfied). An authority problem was affirmatively negated; implementation gaps reduce to one bounded remainder; ownership needs clarification, not conflict resolution.
- **The C-stream classification**: C-1 (round-trip evidence programme) Already Satisfied · C-2 (provenance-carriage generalisation) Partially Required · C-3 (digest-posture completion) Already Satisfied — classified, never commissioned.
- **Dormancy, retirement, and archive assessments** for P-5, P-6, P-8, and `inheritance_sanity.py`; ECOS-B:6 then validated all seven H.3.4 invariant families hold live enforcement without the dormant checker (U1 resolved), leaving `inheritance_sanity.py` as RETIRE CANDIDATE only.
- **The governance stream**: reconciliation (20 RECORDED / 2 PARTIAL-RECORDED / 0 open; 6 routed, 0 UNKNOWN), Tier-6 ratification (six positions ACCEPTED), and this closure — under FM-M1/FM-M2 throughout.

## Key Decisions

- **Charter approved with amendments (B-1…B-8):** the unification premise was superseded — ECOS-B began as classification, not implementation. This decision defined the entire tranche.
- **The BQ-1 gate (B-R5)** was held end-to-end: no implementation stream was commissioned before ECOS-B:5 reported — and after it reported, none was commissioned at all.
- **ECOS-B:5 ruling (13 decisions):** BQ-1 and the O2 interpretation accepted; C-classifications recorded; P-5/P-6/P-8 retained pending; `inheritance_sanity.py` RETIRE CANDIDATE only; ECOS-B:6 commissioned; no archive action; no implementation beyond the C-2 remainder — confirmed as *authorisation-in-waiting, not commissioning*.
- **Reconciliation interview (5 grants):** C-2 routed to ECOS-C charter evaluation as a conscious adoption decision ("not extending ECOS-B into an implementation tranche"); `inheritance_sanity.py` successor-consumption only under the RET-1 preservation doctrine; P-5/P-8 re-routed to the DX Programme and P-6 to ECOS-E as non-lowering concerns; capability assessment ordered and authored; `_diag_golden.py` left at programme-level discretion.
- **Ratification:** six positions ACCEPTED (Reconciliation Report · Capability Record · Routing Table · O2 Interpretation · BQ-1 · Closure Readiness).
- **Closure:** "Authority determines that ECOS-B has met its ratified objectives and is authorised to proceed to closure" — final disposition **CLOSED**.

## What Changed

Nothing ran differently and no code changed — yet the programme's understanding changed materially. Before ECOS-B, the completion model recorded O2 as an open unification outcome and the draft charter assumed round-trip and provenance workstreams. After ECOS-B: the lowering estate is known to be already unified in every sense O2's question could mean — one authority, one chain, one ownership model, one distribution, one execution-resolution path, with no evidence of authority competition, pipeline competition, ownership conflict, or fragmentation. The O2 gap reduced to a single bounded provenance remainder (envelope-exit provenance), and the architecture discussion gained the **Single Resolution** lens: multiple producers, consumers, and composition layers are acceptable; multiple authoritative resolution paths are not. Dormant surfaces now carry recorded purposes, owners, and dispositions instead of ambiguous presence. FM-M1 and FM-M2 completed their first full lifecycle in operational use.

## Residual Work

- **C-2 — K.5-Q3 envelope-exit provenance remainder:** envelope exits (assembly/cluster/scena) receive provenance tags without stripping; persona exits are already enforced and tested. Sole implementation-capable stream evidenced by ECOS-B — routed to ECOS-C charter evaluation; nothing commissioned here.
- **`chord/lowering/inheritance_sanity.py`:** RETIRE CANDIDATE standing; retirement, archiving, and code modification all require future authority; any eventual retirement follows Copy → Verify → Archive → Then Retire with the full path preserved under `archive/retired/`.
- **P-5 / P-6 / P-8:** RETAIN PENDING with recorded destinations (DX Programme ×2; ECOS-E) — activation or evolution decisions belong to their owning programmes.
- **Census uncertainties R-1…R-5** (dynamic-dispatch reachability; upgrade-chain production entry; XM8 pin coverage; corpus-validated round-trip determinism): recorded, non-blocking, carried with the routed items.

## Ownership Transfers

| Item | Destination |
|---|---|
| C-2 provenance remainder | ECOS-C charter evaluation (adopt / defer / re-scope / reject) |
| `inheritance_sanity.py` retirement question | Successor input — future authority act only, RET-1 preservation doctrine |
| P-5 upgrade chain | DX Programme |
| P-8 minor-chord expander | DX Programme |
| P-6 versioning stubs | ECOS-E — Provider Expansion: Cognition & Memory |
| `_diag_golden.py` | Programme-level discretion (no routing) |
| FM-M1/FM-M2 ratification evidence | Combined FM-M1/FM-M2/FM-M3 review after this closure (register §B17/B18) |

## Successor Inputs

`SUCCESSOR_INPUTS.md` carries the full remainder set with verbatim destinations; `SUCCESSOR_TRANCHE_CHARTER.md` proposes the next tranche: **ECOS-C — Registry Unification & Semantic Resolution** (DRAFT, NOT APPROVED) — the consolidation tranche under *unify-first-extend-second*, anchored on O3 and the O8 discovery model, carrying the C-2 adoption decision, applying the Single Resolution lens, reflecting the closure ruling's Programme Observation (ECOS-B discovered a lowering *interpretation and disposition* problem, not a unification problem), and hosting the first live FM-M3 trial (Authority Context Capture) at its opening. ECOS-C remains NOT OPENED; its opening is a separate authority event.

## Executive Summary

ECOS-B set out to determine whether the lowering pipeline needed unifying, and answered with evidence that it did not: the estate already resolves through one authority, one chain, one ownership model, one distribution, and one execution-resolution path, so the anticipated unification problem dissolved into a ratified O2 interpretation, one bounded provenance remainder (routed to ECOS-C as an adoption decision), one retirement candidate held with no retirement authority, and clean ownership routings to the DX Programme and ECOS-E. The tranche ran entirely read-only under an evidence-first ruling, completed reconciliation, Tier-6 ratification, and closure with zero open decisions and zero unknown destinations, and doubled as the successful first lifecycle for the FM-M1 executive-summary and FM-M2 canonical-identifier methodology trials — leaving ECOS-C (Registry Unification & Semantic Resolution) with a draft charter, a classification estate to consume, and a clearer architecture lens than the programme opened with.

> Informational and non-authoritative (FM-M1). The authoritative records of this tranche remain the session log, DECOR, ADRs, and authority records: `session-log.md` · `DECOR.md` · `closure-record.md` · `ratification-record.md` in this directory. Where this summary differs from an authoritative record, the record governs and the summary is corrected.