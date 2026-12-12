# DP-D2 — Conditioning Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Perspective Conditioning and Multi-Perspective Conditioning models — conditioning inputs, perspective materialisation, multi-perspective conditioning, conditioning provenance, conflict-strategy disclosure, understanding-formation interaction, replay identity, and provider conditioning boundaries — with conditioning kept distinct from lens definition, understanding formation, governance decision logic and tension derivation (DP2-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/lens/conditioning.go` (declared-surface resolution), `lattice/internal/perspective/workingset.go` (closed effect set), `lattice/internal/lens/execute.go` (conditioned execution + replay-drift refusal), `synthesis_test.go` (LensConditioningDigest as divergence pin), LV02 journals (conditioning digests on record), MPV evidence (`LRV2-MPV-RL1`), and WSG-C4 §5 (conditioning provenance in the acceptance record). Review target: `website/lattice/custom/*.html`.

## 3. Findings

### 3.1 Conditioning inputs and provenance

**Finding.** Before this commission, no hand-authored page documented what conditioning actually takes as input or what it leaves on the record. The realised model is specific and auditable: a lens record's declared Purpose, Scope, GovernanceRules and Vocabulary resolve into conditioning carriage (ReasoningEmphasis, DomainSalience, ExplanationEmphasis, Concepts), the run carries a lens conditioning digest, and declared surfaces are consumed exactly as declared — never repaired or coerced, with typed CONDITIONING FAILURE refusals for incomplete declarations.

**Evidence.** `conditioning.go` L9–L32 (declared surface → carriage mapping), L108–L120 (typed refusals), LV02 journals carrying conditioning digests.

**Determination.** Supplemented. `perspectives-and-lenses.html` now carries the dedicated conditioning section (inputs, carriage, digest, formation boundary). DP2-AC1 satisfied in the hand-authored corpus.

**Implication.** The conditioning digest is now user-visible as the explainable-divergence pin; this strengthens replay storytelling already present in `lens-scenarios.html`.

### 3.2 Single- versus multi-perspective distinctness

**Finding.** `multi-perspective.html` covers multi-perspective behaviour as exercised in the MPV legs (same corpus read per perspective, each reading journaled and replayed), and `capability-map.html` now indexes it as its own entry. The distinction between single-perspective and multi-perspective conditioning was present in the scenario prose but had no capability-map visibility.

**Evidence.** `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` (TestMPV 9/9 PASS, re-executed); `multi-perspective.html` prose; capability-map as edited (DP-D8 change C-03).

**Determination.** DP2-AC2 satisfied: both behaviours remain distinguishable, and both are now discoverable from the map.

**Implication.** No further hand edit required for this area.

### 3.3 Documentation matches accepted runtime behaviour

**Finding.** One conflict found and corrected: `capability-map.html` claimed "Lenses chain together to condition a perspective" — the conditioning target is the understanding event's reasoning over the fabric, not the perspective object. Also `emerging-understanding.html` claimed selection strategies include "weighted blends of relevance, priority and interpretive weight", contradicting the deliberately closed effect set (Include/Exclude/Prioritise; Weight refused as an unrealised surface).

**Evidence.** `internal/lens/execute.go` (chain conditions the formed estates of the run); `internal/perspective/workingset.go` (closed effect set, no Weight); doctrine posture that refusal of Weight is deliberate, not an omission.

**Determination.** Both corrected (DP-D8 changes C-02, C-04; DP-D9 items DP-UC-01, DP-UC-02). DP2-AC3 satisfied after corrections.

**Implication.** These are prose alignments to accepted runtime behaviour; no doctrine amended, no behaviour changed.

### 3.4 No new conditioning capability claimed without evidence

**Finding.** The supplements describe only evidenced behaviour: declared-surface resolution, carriage, digest, fail-closed refusal, replay-drift refusal, and MPV-conditioned legs. Provider conditioning boundaries (what a generation provider may and may not influence once conditioning has fixed the reading) remain described at the level the capture-and-pin evidence supports; no provider-side conditioning capability is claimed beyond that.

**Evidence.** Cross-check of every new sentence in the diff register (DP-D8) against a runtime evidence source.

**Determination.** DP2-AC4 satisfied. The conditioning concept node remains absent from the generated graph (concept creation routed as FUTURE-DOC, DP-D10); no documentation claims graph coverage that does not exist.

## 4. Mandatory distinction check

| Distinction required by the commission | Preserved? | Where |
|---|---|---|
| Conditioning ≠ lens definition | YES | perspectives-and-lenses.html: "Conditioning: how a lens is put to work" (a lens declares; conditioning resolves the declaration at run time) |
| Conditioning ≠ understanding formation | YES | Same section: "Conditioning is not understanding formation… formation then does the interpreting" |
| Conditioning ≠ governance decision logic | YES | Same section: "governance still decides what is admitted as knowledge" |
| Conditioning ≠ tension derivation | YES | No page couples conditioning to tension; cognitive-tension.html derives tension from divergence and opposition only |

## 5. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP2-AC1 — conditioning inputs, outputs and provenance documented | PASS | §3.1 supplement |
| DP2-AC2 — single- and multi-perspective behaviour distinguishable | PASS | §3.2 |
| DP2-AC3 — documentation matches accepted runtime behaviour | PASS | §3.3 corrections |
| DP2-AC4 — no new conditioning capability claimed without evidence | PASS | §3.4 evidence cross-check |

## 6. Determination

**DP-2 Conditioning Documentation Preservation: EXECUTED.** Conditioning is now a documented, user-visible stage in the hand-authored corpus, kept distinct from lens definition, formation, governance and tension, with every supplement anchored to realised runtime evidence. The generated-graph conditioning concept gap is routed to future work (DP-D10) and is not claimed as covered here.
