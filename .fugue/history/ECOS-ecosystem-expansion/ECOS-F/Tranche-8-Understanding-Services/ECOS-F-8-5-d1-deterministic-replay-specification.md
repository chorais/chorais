# ECOS-F:8:5 — D-1 Deterministic Replay Specification

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable defines and validates replay obligations for the Understanding
> Artefact class. It constructs **no runtime replay machinery**, creates no
> implementation, no Engram construction, no discovery grammar or runtime,
> no RE-EVALUATE machinery and no Engram Boundary evidence (commission §3/§7;
> §10). It amends no doctrine, no ADR, no D-CON register, no replay
> obligation (R-1..R-6 are consumed as ratified), no B-1..B-5 rule, and no
> trust/provenance/seam doctrine. It persists no trust verdict and introduces
> no trust state or propagation. DP-5-1..DP-5-5 are consumed exactly as
> adopted governing dependencies (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-7) —
> never reinterpreted or redefined. Semantic-only specification: no
> serialisation format is adopted (ADR-0157 D-11; routed concern RC-3,
> :8:1 D-8).

---

## 1. Commission question answered

This deliverable is the master specification answering the commission
objective (§3, L61–81): to demonstrate that an Understanding Artefact can
be replayed deterministically under the certified architecture, by
determining **what must be replayed, what may vary, what must remain
invariant, how replay evidence is produced, and how replay interacts with
trust-at-use**. It carries the objective-level determination; Q1/Q2 are
elaborated in D-2, Q3 in D-3, Q4 in D-4, Q5 in D-5, Q6 in D-6, Q7 in D-7.
Serves AC-8-5-1..AC-8-5-10 in concert with D-2..D-8 and the common
criteria C-1..C-6 (commission §8).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| Commission §4 governing principle | **RP-1** replay shall reproduce the Understanding Artefact; **RP-2** replay shall reproduce provenance; **RP-3** replay shall reproduce references; **RP-4** replay shall reuse Registry Seam resolution requirements; **RP-5** replay shall re-execute Layer-B trust evaluation; **RP-6** trust verdicts shall never be replayed — summarised by the Authority as: "Replay reproduces production. Replay does not reproduce trust." | `ECOS-F-8-5-commission-authority-act.md` §4 L82–114 |
| AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 AD-5 | Replay obligations **R-1..R-6** ratified as the F:8 replay model: R-1 deterministic replay of understanding production; R-2 pinned inputs (carried as PR-1..PR-6 or canonical digests, never unpinned ambient state); R-3 provider independence (M6-9); R-4 replay is an Understanding concern (Engram outcome taxonomy out of scope); R-5 round-trip byte-identity for persisted evidence; R-6 fail-closed replay on unpinable inputs | `ECOS-F-8-0-d7-deterministic-replay-review.md` §1 (consumed as ratified) |
| AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-7 | **DP-5-1..DP-5-5** adopted as governing dependencies of this work unit, binding, not reinterpretable (commission §2 L40–59) | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §2 |
| :8:1 D-6 I-E | Replay invariants INV-8-21 (fully pinned inputs), INV-8-22 (byte-identical re-execution: same content, same provenance chain structure, same identity semantics), INV-8-23 (unpinable input fails closed typed), INV-8-24 (provider independence), INV-8-25 (no governance effect, no Engram conversion) | `ECOS-F-8-1-d6-invariant-catalogue.md` L68–76 |
| :8:0 D-8 §7 | Approved replay posture of the class (R-1..R-6 summary) | `ECOS-F-8-0-d8-understanding-artefact-specification-proposal.md` §7 |
| :8:7 D-1/D-2/D-4 | Accepted integration estate: FF-4-only-reachable seam resolution at Revision 14; four-phase stateless Layer-B lifecycle; five-layer integrated failure model with exactly-once ownership precedence | `ECOS-F-8-7-d1/d2/d4-*.md` (accepted) |

No position above is restated in altered form anywhere in this work unit.

## 3. Definition of deterministic replay

**Deterministic replay** is the re-execution of an Understanding Event
constrained to pinned inputs, producing evidence that production is
deterministic. It is the **certification lens on production, not a second
production path**: a replay run is an Understanding Event execution whose
outputs are compared and evidenced rather than admitted as new
understanding (:8:0 D-7 §4). Replaying reproduces:

- **the artefact** (RP-1) — the produced Understanding Artefact record,
  byte-identical on the identity-bearing surfaces (INV-8-22);
- **the provenance** (RP-2) — the same provenance chain *structure*:
  identical PR-1..PR-6 element structure, identical reference classes
  (R-C2..R-C5), append-only per CR-5 (INV-8-22; :8:4 D-2/D-3);
- **the references** (RP-3) — the same set of deterministic,
  deterministic-in-intent designations (INV-8-20), each re-resolved at
  replay-time use points through the Registry Seam (RP-4; DP-5-1).

And it re-executes: **Layer-B trust evaluation** at every replay-time use
point (RP-5), from the stateless lifecycle consumed at :8:7 D-2 §4 —
while **never replaying a trust verdict** (RP-6; INV-8-27; DP-5-3).

## 4. What must be replayed, what may vary, what must remain invariant

| Determination (commission §3) | Content |
|---|---|
| **Must be replayed** | Artefact production over the pinned input set (§5); provenance carriage reproduction (RP-2); every resolution-bearing reference through the seam at the pinned revision (RP-3/RP-4; DP-5-1); Layer-B evaluation at each replay-time use point (RP-5; DP-5-3); failure-path behaviour under the same fail-closed laws (DP-5-4) |
| **May vary** | Nothing on the byte-identity surface. Execution phenomena outside identity may vary only where they cannot affect identity-bearing output: the time and place of the replay run, the persistence substrate on which evidence rides (subject to provider independence, R-3/M6-9/INV-8-24), and the trace corpus composition (an evidence-sufficiency concern, not a determinism one) |
| **Must remain invariant** | Artefact identity `{ecos/understanding, name, version}` (INV-8-1..8-3, 8-6); provenance chain structure (INV-8-22); the reference set and its deterministic intent (INV-8-20); the consulted register revision — 14 and nothing else (DP-5-1-c; `seam.go` L54–57, L190–193) |

## 5. Replay inputs — the pinned set

Replay inputs are **exactly the pinned carriage set** (DP-5-2 closing
obligation): every replay-required input is carried as provenance
(PR-3 Lineage / PR-4 Evidence) or as a canonical digest; no unpinned
ambient input exists (INV-8-21). The historical replay-pinning model
(knowledge state, perspective, lens chain, reasoning goal, strategy,
provider, provider version, model version, context — :8:0 D-7 R-2) is
realised through that carriage, not alongside it. Two consequences:

1. An input that cannot be pinned makes replay **impossible by
   construction** — the replay refuses, typed, fail-closed; it never
   approximates or substitutes inputs (R-6; INV-8-23; DP-5-4-a).
2. Replay re-derives every derived quantity (resolution outcomes,
   evaluation conditions) from pinned inputs; it never restates a
   previously observed outcome as if it were an input (DP-5-1-b;
   `seam.go` L139–143: outcomes are "conditions, never records").

## 6. Replay phases

| Phase | Behaviour | Law consumed |
|---|---|---|
| **P-1 Pinning validation** | Verify the pinned carriage set is complete and answerable: PR-1..PR-6 floor, canonical digests, deterministic references. Any unanswerable element → typed fail-closed refusal (provenance-incompleteness class, D-6 FM-5) | INV-8-21/8-23; R-6; DP-5-2 |
| **P-2 Re-execution** | Re-run the deterministic production of the Understanding Event against the pinned inputs; every resolution-bearing use point re-resolves through the Registry Seam at Revision 14 (FF-4-only-reachable; no persisted locator, no cached resolution) | RP-1..RP-4; DP-5-1; D-3 of this work unit |
| **P-3 Replay-time trust evaluation** | At each replay-time use point reached, Layer B re-evaluates from its D-3 inputs reconstructed in the replay context; the verdict governs the use and is discarded — never cached, never compared, never recorded | RP-5/RP-6; DP-5-3; D-5 of this work unit |
| **P-4 Comparison and evidence** | Compare the replay-produced artefact and provenance chain structure against the original production's persisted record via canonical digests (PR-6 Integrity Context; R-5 round-trip byte-identity); produce the evidence record (D-7). Comparison mutates nothing | INV-8-22; R-5; DP-5-5-a |

## 7. What replay does not do

- **No governance effect.** "Replay produces no governance effect and
  never converts a replayed artefact into an Engram; replay is an
  Understanding concern only" (INV-8-25; R-4; :8:0 D-7 §4).
- **No admission of understanding.** Only replay *evidence* records may
  persist, and they enter through admission themselves if persisted
  (:8:0 D-7 §4; :8:1 D-7 §4) — no self-admission path.
- **No chain rewrite.** Replay never amends the original record's
  provenance to make re-execution succeed; no "repair-by-replay"
  (CR-5; DP-5-4-e; :8:1 D-3 §3).
- **No trust state.** The replay run creates, carries and persists no
  trust state, exactly as production does (C-3; INV-8-26/8-28; DP-5-3).
- **No runtime machinery.** This specification defines and validates
  obligations; it constructs none (commission §3 L78–80; §7 L265–268).
- **No Engram Boundary evidence.** The Engram half of M6-10 and
  B-1..B-5 belong to ECOS-F:8:6 (commission §10; DP-6-1..DP-6-5
  consumed-not-redefined; D-7 §6 of this work unit).

## 8. Replay evidence obligations

Evidence production is specified in **D-7** (M6-10 Evidence Model),
mapped from DP-5-5-a..e. Failure-path evidence obligations are specified
in **D-6** (DP-5-5-d). Certification mapping to M6-10, CP4-C1..CP4-C8
and the Understanding Capability Extension is **D-8**.

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-1 Replay identity model formally defined | PASS (with D-2) | D-2 §3–§4 |
| AC-8-5-2 Replay equivalence model formally defined | PASS (with D-2) | D-2 §5–§7 |
| AC-8-5-3 Replay uses Registry Seam requirements unchanged | PASS (with D-3) | §6 P-2; D-3 §4–§7; DP-5-1 consumed verbatim |
| AC-8-5-4 Replay preserves provenance monotonicity | PASS (with D-4) | §7; D-4 §5; CR-5 |
| AC-8-5-5 Replay re-evaluates Layer-B trust | PASS (with D-5) | §6 P-3; D-5 §4–§5; RP-5 |
| AC-8-5-6 Replay never reuses trust verdicts | PASS (with D-5) | §6 P-3; D-5 §3, §6; RP-6; INV-8-27 |
| AC-8-5-7 Replay failure classes are typed | PASS (with D-6) | D-6 §3 (FM-1..FM-5) |
| AC-8-5-8 Replay mismatch fails closed | PASS (with D-6) | D-6 §3 FM-2; §5 |
| AC-8-5-9 M6-10 evidence model is complete | PASS (with D-7) | D-7 §3–§5; DP-5-5-a..e |
| AC-8-5-10 No accepted ECOS-F:8 baseline is weakened | PASS | §2 (consumed unchanged); D-8 §5 floor mapping |

*End of D-1.*
