# DP-D3 — Knowledge Evolution Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Knowledge Evolution model — knowledge formation and persistence, revision lineage, supersession, retirement, tombstone behaviour, historical reconstruction, relationship and understanding evolution, and preservation obligations — with the truth taxonomy (Current / Historical / Superseded / Retired) intact and "Retirement deletes nothing. Retirement closes." faithfully represented (DP3-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/repository/chains.go` (tombstone terminality DEL-3/DEL-4), `lattice/internal/reeval/outcomes.go` (RO-1..5), `lattice/internal/iceberg/` (rehydrate.go RH-1..5, catalogue.go, trigger.go T1..6), Iceberg dispositions (IR-D4, IR-D7), Knowledge Evolution ADRs (ADR-0136/0137), and the session hand-off finding that the preservation layer was effectively invisible in the user corpus. Review target: `website/lattice/custom/*.html`.

## 3. Findings

### 3.1 Lifecycle transitions map to accepted runtime behaviour

**Finding.** The evolution narrative pages (`knowledge-evolution.html`, `candidates-and-promotions.html`, `decay-and-strengthening.html`, `evolving-knowledge.html`) describe formation → candidate → governed promotion → re-evaluation → supersession/archive in terms consistent with realised behaviour: re-evaluation outcomes are typed (RO-1..5), promotion is governed, and knowledge only narrows.

**Evidence.** `internal/reeval/outcomes.go`; `cmd/lattice reeval` behavioural evidence; scenario pages quoting recorded runs.

**Determination.** DP3-AC1 satisfied for the hand-authored corpus. No contradiction found between evolution prose and runtime behaviour.

**Implication.** No correction required in this area; the gap was preservation-side (§3.2), not evolution-side.

### 3.2 Historical truth is never presented as current truth

**Finding.** Two claims required qualification. `evolving-knowledge.html` stated that "rehydration brings it back into the fabric intact" — unqualified, this implies archived material returns to operational use automatically, which contradicts the accepted outcome model (REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID), the governance-gated restore contract, and the retired-never-restored rule. `conflict-and-dissonance.html` ("you can go back and see what was believed before") and `cognitive-tension.html` ("tension history is free") implied frictionless historical access; reconstruction is a governed operation over preserved material, disclosure is not a standing service, and historical access control is a WS-S concern currently served by fail-closed seams (DenyAllHistoricalAccess).

**Evidence.** `internal/iceberg/rehydrate.go` (outcome model), `internal/iceberg/hooks.go` (DenyAllHistoricalAccess placeholder, fail-closed), IR-D7 (current vs historical truth enforcement), IRT-5 (retired chain preservation: retirement closes, nothing deleted), IPD-PD-10 (historical truth preserved forever, current truth served).

**Determination.** All three qualified (DP-D8 changes C-08, C-09, C-10). Each page now distinguishes: preserved forever, disclosable and reconstructable as history, governed restore, retired chains never restored to operational use. DP3-AC2 satisfied after corrections.

**Implication.** This is the single most important DP-3 correction: the pages now carry IPD-PD-10 rather than an implicit "archive is soft delete with undo".

### 3.3 Evolution and preservation responsibilities remain distinct

**Finding.** Knowledge evolution (how accepted knowledge changes) and preservation (how everything that has ever been accepted is kept) were conflated in user prose by absence: the corpus described evolution exhaustively and preservation almost not at all, so "archive" read as the end of the story. The correction separates them: evolution narrows and supersedes; preservation retains everything evolution retires.

**Evidence.** Iceberg dispositions (IPD-PD-1..10); `internal/iceberg/catalogue.go` (custody tracking distinct from lifecycle state).

**Determination.** Supplemented: `recovery.html` now carries the operational preservation section (4R contracts, catalogue, rehydration outcomes, corruption handling), and `capability-map.html` carries a "Preservation and rehydration" entry. DP3-AC3 satisfied.

**Implication.** The distinction is now visible to users without merging the two doctrines.

### 3.4 Revision and lineage obligations traceable

**Finding.** Revision disclosure and lineage appear across the corpus where required (supersession chains, derived-from explanations in the tension pages, replay lineage in the determinism pages). Missing-lineage situations are disclosed rather than fabricated (UTT-N2 posture inherited by the understanding-tension pages).

**Evidence.** UT-01 deliverables and disposition (lineage explains, does not derive); `cognitive-tension.html` and `conflict-and-dissonance.html` post-correction.

**Determination.** DP3-AC4 satisfied.

### 3.5 Truth taxonomy representation

**Finding.** The four-truth taxonomy (Current / Historical / Superseded / Retired) is enforced in runtime and doctrine but was named nowhere in the user corpus. This is a coverage gap, not a contradiction.

**Evidence.** Corpus-wide grep: zero truth-taxonomy framing outside the newly corrected sentences.

**Determination.** Routed as FUTURE-DOC (a dedicated truth-taxonomy user page, DP-D10). The corrected sentences now carry the operative rule (historical disclosed, current served) without requiring the full taxonomy page to exist first.

**Implication.** Honest scope: DP-3 is satisfied by traceability and correction; the taxonomy page is a future enrichment, explicitly registered.

## 4. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP3-AC1 — every documented lifecycle transition maps to accepted runtime behaviour | PASS | §3.1 |
| DP3-AC2 — historical truth never presented as current truth | PASS | §3.2 corrections |
| DP3-AC3 — evolution and preservation responsibilities distinct | PASS | §3.3 supplements |
| DP3-AC4 — revision and lineage obligations traceable | PASS | §3.4 |

## 5. Determination

**DP-3 Knowledge Evolution Documentation Preservation: EXECUTED.** The corpus preserves the accepted evolution model and now also carries the preservation half of the story, with the rehydration, historical-access and tension-history claims aligned to the accepted truth doctrine. "Retirement deletes nothing. Retirement closes." is now represented operationally in user-facing prose, not merely held in programme record.
