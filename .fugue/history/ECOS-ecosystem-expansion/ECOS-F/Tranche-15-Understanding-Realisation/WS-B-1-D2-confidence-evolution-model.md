# WS-B-1-D2 — Confidence Evolution Model

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01 (PASS WITH CONDITIONS; WS-B-1 COMPLETE · ACCEPTED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: Authoritative Confidence Foundation deliverable (WS-B-1-D2) -->
<!-- Conditions: COND-B1-A (RA-C1..C5 active obligations), COND-B1-B (confidence class-owned), COND-B1-C (DP-UE-D sole Understanding Confidence path), COND-B1-D (F-1..F-11 traceable until dispositioned) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/ (candidate original preserved) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Citations file + locator; SILENT stated as SILENT; analyst proposals labelled RECOMMENDED.

---

## 1. Ground truth: the single existing mutation path

Every confidence change in the realised estate occurs through **wholesale successor replacement**:

- `lattice/internal/operator/session.go` L130–155: `Update` supersedes a record via `CraftSuccessor`; the new record carries the new confidence value. There is no in-place confidence mutation anywhere in the estate.

This is consistent with the ratified mutability law (D1 DP-C=B: engrams evolve only through Understanding Events; DP-H: no-removal invariant; MUT-8: nothing evolves by deletion) and with UPS-2 succession semantics (illustrated 0.60→0.72→0.84, LS-5).

**Consequence:** confidence evolution in F:15 is *not* an adjustment engine bolted onto records — it is a family of governed **candidate-producing and succession-producing channels**. This deliverable enumerates those channels and their gates.

## 2. Ratified evolution doctrine (cited, binding)

| Doctrine | Source | Effect |
|---|---|---|
| Evolution must be evidence-backed and policy-approved | IA-07 §12.4 ("Canonical and Perspective Confidence may evolve. Such evolution must be evidence-backed and policy-approved") | No channel may change confidence without both |
| Policies own Decision; handlers own Recommendation | IA-07 §10.3 | Every evolution flow is recommend→decide, never compute→commit |
| Usage alone shall not imply confidence increase | IA-07 §12.5 | Usage telemetry may never be a confidence-raising channel |
| Understanding execution never directly mutates confidence | IA-05 §12.1, §6.5; IA-05-AC9; ADR-0123 D5 | Understanding emits **Confidence Adjustment Candidates** (ADR-0123 D-2 candidate kinds, fa-knowledge.yaml L1187–1197) |
| Stimulus never directly mutates confidence | IA-06 §11.3; IA-06-AC14 | Stimuli are observation/trigger inputs, never mutation channels |
| Re-Evaluation never directly mutates authoritative artefacts | IA-09; IA-09.16 | Re-evaluation produces candidates through governance and lifecycle processes |
| Confidence change → Re-Evaluation **Candidates** only | D13 DP-3=B | Governed thresholds exceeded → candidate creation; execution remains governance-gated |
| Confidence is one maturity factor, never maturity | D13 DP-4=B; IA-08-AC18; PSU-008.17 | Maturity evolution never writes confidence directly |
| Thresholds select; they never modify | ADR-0121 D3 | Threshold crossings select candidate routes; they never write values |

## 3. The ratified evolution channels (RECOMMENDED enumeration)

Five channels, each grounded in an existing corpus mechanism. No sixth channel may be assumed.

**C-1. Successor craft (existing, realised).** Confidence changes ride record succession (`session.go` L130–155). The supplying principal is attributed; admission validates under the D1 rules. This remains the **only direct write path** in F:15.

**C-2. Re-Evaluation Confidence Review (defined, unrealised).** Confidence Review is one of four ratified re-evaluation passes (ADR-0132 D4; IA-09 §6.1/§6.2, Addendum B), producing "Confidence Candidate" outcomes. Under DP-G (candidates-only mutation) and DP-3=B, a Confidence Candidate becomes a confidence change only through governance decision, executed as C-1 succession. **F:15 obligation:** materialise the candidate pathway; never the direct path.

**C-3. Understanding Confidence Adjustment Candidates (defined, unrealised).** Understanding execution emits Confidence Adjustment Candidates (ADR-0123 D-2 kinds; fa-knowledge.yaml L1187–1197). Owning systems decide (candidate discipline, INV-3). Under DP-6, understanding **may recommend**; the recommendation never self-executes.

**C-4. Reinforcement / Enriched outcomes (defined, unrealised).** Re-Evaluation "Enriched" outcomes: artefact "gains evidence, confidence, relationships or provenance" (ADR-0132 D5); imported knowledge "may influence confidence … without bypassing existing fabric controls" (knowledge-exchange F:11.10). Outcome classes exist; no reinforcement formula is defined anywhere (SILENT on mechanics) — any formula is implementation-defined under IA-07-O2 and bounded by the D3 threshold model.

**C-5. Synaptic evidence accumulation (externalised).** Relationship Confidence accumulates with evidence (synaptic §6; ADR-0118 D9); Synaptic evolves it, Lattice stores the resulting knowledge. Lattice implements **no** relationship-confidence computation; it implements storage and carriage only.

## 4. Decay: read-only signals, no formula

- "Confidence Decline" is a decay *indicator* consumed read-only by lifecycle (operational-model L131–153; ADR-0136 D1).
- Relationship decay "may reduce" confidence and is reversible (ADR-0118 D7) — Synaptic-side.
- Trust posture confidence is "derived from recorded evidence, never from silent decay" (ADR-0134 D2).

**Corpus position:** SILENT on any decay formula. RECOMMENDED posture: F:15 implements decay as *signal production and read-only consumption* only; any numeric decay rule remains an IA-07-O2 implementation-defined policy parameter bounded by D3 thresholds. No decay formula is canonised by WS-B-1.

## 5. Promotion and demotion

- No promotion/demotion formula exists anywhere in the corpus (SILENT on mechanics — D13 pack D13-D2 §D2.2).
- Demotion is an outcome class ("Decrease Confidence" — operational-model §3 L173–185; ADR-0136 D4), executed via the same candidate→governance→succession pipeline.
- There is **no confidence promotion ladder** in Lattice semantics: "confidence does not pre-assign status" (ADR-0118 D9) and promoted knowledge admits at Supposed "regardless of the confidence that produced the promotion" (ADR-0118 D9). Confidence evolution never moves a record across governance states.

## 6. Engram and Understanding Confidence evolution (special cases)

- **Engram Confidence** evolves with the engram's own lifecycle: low-confidence exploratory engrams are highly mutable (engram-model L727); engram trust is never auto-derived from source-assertion trust (engram-model L773). Engram confidence changes occur via C-1/C-2 only.
- **Understanding Confidence** (D13 DP-5=B) is assigned at construction time (DP-E copy) and thereafter behaves as part of the persisted immutable Event/Engram Candidate. It does not independently evolve post-construction; a changed understanding of the same question is a **new Understanding Event** (D1 DP-D=A, DP-F no structural merge).

## 7. What evolution may never do

- Never accept, approve, authorise, promote or govern (D13 §10).
- Never mutate knowledge-state directly from understanding, stimulus or re-evaluation execution (§2 table).
- Never raise confidence from usage alone (IA-07 §12.5).
- Never delete or rewrite a prior value in place (MUT-8; DP-H; no-removal invariant).

*End of WS-B-1-D2.*
