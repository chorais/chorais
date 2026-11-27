# ECOS-F:8:5 — D-9 Authority Recommendation Package

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable packages the work unit's replay findings, unresolved
> concerns, certification posture and readiness recommendation for
> **ECOS-F:8:8** (Certification Evidence Assembly) and **ECOS-F:8:V-01**
> (Independent Validation). It is advisory: authority determination
> remains external to this work unit. It constructs no runtime replay
> machinery and no implementation; it amends no doctrine, no ADR, no
> D-CON register, no replay obligation, and no B-1..B-5 rule; it
> persists no trust verdict and introduces no trust state (commission
> §7). DP-5-1..DP-5-5 are consumed as governing dependencies without
> reinterpretation. Semantic-only specification: no serialisation format
> is adopted (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

Commission §6 D-9 (L244–252): an Authority Recommendation Package
containing **replay findings, unresolved concerns, certification posture,
and readiness recommendation**. Serves **S-10** (successor certification
assembly can consume outputs without ambiguity) and the successor
direction (commission §11 L405–419: :8:8, then :8:V-01; no successor
work package opened by this determination).

## 2. Replay findings

| # | Finding | Basis |
|---|---|---|
| **F-8-5-1** | Deterministic replay is formally characterised and realisable under the certified architecture without new machinery concepts: replay is re-execution of Understanding Event production over the pinned carriage set, with re-resolution through the seam and re-evaluation of Layer B at replay-time use points, producing digest-based comparison evidence | D-1 §3–§6; R-1..R-6; INV-8-21/8-22 |
| **F-8-5-2** | Replay identity is fourfold (artefact, provenance-structure, reference, certification), each identity consumed rather than invented; the byte-identity surface is exactly artefact + provenance chain structure + identity semantics + reference set | D-2 §3–§4; DP-5-3 determinism boundary |
| **F-8-5-3** | The governing principle separates cleanly in practice: byte-identity covers artefact and provenance carriage; **trust verdicts are structurally excluded** from the determinism surface because they were never records — replay re-executes trust evaluation instead of reproducing trust | D-5 §3; RP-5/RP-6; :8:7 D-2 §4 |
| **F-8-5-4** | Registry Seam resolution requirements are reused unchanged at Revision 14; resolution is deterministic under RG-1 exactness, so replay of resolution-bearing paths is well-defined; resolution failure at replay is FF-4 (or a construction refusal), typed, fail-closed | D-3 §3–§6; `seam.go` L54–57, L108–113, L190–193; `register.yaml` L412–419, L441–451 |
| **F-8-5-5** | CR-5 provenance monotonicity is preserved under replay trivially (the original chain is read-only for the whole run) and strongly (the replayed chain must be structurally identical to the original); no repair-by-replay path exists | D-4 §5; DP-5-2-d; DP-5-4-e |
| **F-8-5-6** | All five commission-required failure classes are typed, fail-closed, conditions-not-records, and owned through the consumed precedence laws (Discovery → Resolution → Trust → Compatibility; earliest applicable layer; exactly once) with **no new failure class** | D-6 §2–§5; DP-5-4-a..e; ADR-0157 D-8; ADR-0152 D-H |
| **F-8-5-7** | The M6-10 evidence model is complete for the replay half: five evidence elements (E-1..E-5) trace one-to-one to DP-5-5-a..e, with production requirements (certified-grade re-realisation, round-trip evidence identity, admission for persisted evidence, corpus sufficiency categories, no trust content, CR-9 discipline) | D-7 §3–§4; DP-5-5 |
| **F-8-5-8** | Certification mapping resolves entirely within the existing CP-4 lineage and the Understanding Capability Extension's E-5 claim group — no new certification family, no CP-5, no floor claim disturbed | D-8 §3–§5 |

## 3. Unresolved concerns

| Concern | Disposition |
|---|---|
| **None raised by this work unit.** No constitutional ambiguity, doctrinal gap, or scope question was encountered that D-1..D-8 could not resolve by consumed law | — |
| Standing routed concerns **RC-2..RC-6** remain routed and were not proceeded against; **RC-1** remains CLOSED (Revision 14 governing baseline); **RC-3** (serialisation format) remains routed — all deliverables are semantic-only, defining equivalence over canonical digests and identity semantics without adopting a format (ADR-0157 D-11) | :8:1 D-8 register; commission §7; C-6 |
| Any replay-input carriage-shape ambiguity arising at demonstration time (e.g. context carriage shape, :8:0 D-7 §5 item 4) is **pre-routed to D-CON-1 CR-3** rather than resolved locally, per the adopted recommendation | :8:0 D-7 §5; governing discipline |

The AN-2 bar (AC-08-2/ADR-C11 territory — discovery materialisation,
visibility scope, retrieval ranking, discoverability policy) was not
approached at any point (C-6).

## 4. Certification posture

- **Posture**: replay obligations defined and validated at
  specification grade; M6-10 replay-half evidence model established
  (AC-8-5-9); certification mapping complete (S-9); all common criteria
  and AC-8-5-1..AC-8-5-10 assessed PASS (execution record §7).
- **Grade boundary (explicit non-claim)**: behavioural replay
  certification finality remains with **ECOS-F:8:8** (evidence
  assembly), **ECOS-F:8:V-01** (independent validation), and **authority
  acceptance**. This work unit claims no executed replay run, no
  observed byte-identity, no observed FF-4/FF-9/FF-10 condition, and no
  observed trust verdict — all behavioural evidence is a recorded
  obligation (D-7 §5; D-6 §6).
- **Engram half**: untouched; M6-10 completes only with :8:6's B-1..B-5
  evidence, interfaced via DP-6 (D-7 §6; commission §10).
- **No baseline weakened**: every accepted ECOS-F:8 output (:8:0
  ratified obligations; :8:1–:8:4 accepted realisations; :8:7 accepted
  integration) was consumed by reference; none amended, reclassified or
  weakened (AC-8-5-10; C-1).

## 5. Readiness recommendation

| # | Recommendation | Target |
|---|---|---|
| R-1 | Proceed to **ECOS-F:8:8 Certification Evidence Assembly** consuming, as mandatory inputs: D-1..D-8 of this work unit, the DP-5 mappings, and the :8:6 deliverables when available; assemble the E-1..E-5 replay corpus alongside :8:6's boundary corpus into the M6-10 evidence set | :8:8 |
| R-2 | Require the :8:8 replay corpus to meet the D-7 §4 production requirements verbatim (certified-grade re-realisation, round-trip evidence identity, admission for persisted evidence, corpus sufficiency categories, zero trust content, CR-9 discipline) | :8:8 |
| R-3 | Treat replay-mismatch fail-closed behaviour (AC-8-5-8) and the zero-trust-state-across-replay-run property (DP-5-5-c) as mandatory demonstration targets, not optional coverage | :8:8/:8:V-01 |
| R-4 | Subject the assembled M6-10 evidence (both halves) to **ECOS-F:8:V-01 Independent Validation** before tranche closure; validation scope includes the specification-grade claims of D-1..D-8 and their behavioural witnesses | :8:V-01 |
| R-5 | Hold certification finality with the Authority: tranche closure should require :8:8 assembly complete, :8:V-01 validation returned, and :8:6's B-1..B-5 evidence present — no replay half standing in for the Engram half | Tranche closure |

**Readiness determination (advisory):** the accepted integration estate
plus this work unit's outputs give :8:8 an unambiguous, complete input
set for the replay half of M6-10 (S-10 satisfied). No blocker, no
unresolved concern, and no scope question stands between this package
and :8:8 commissioning.

## 6. Authority disposition requested

| # | Disposition sought |
|---|---|
| A-1 | Accept D-1..D-8 as the replay-obligation specification and M6-10 replay-half evidence model for ECOS-F:8 |
| A-2 | Note the explicit non-claim (§4) and hold behavioural replay certification finality for :8:8/:8:V-01/authority acceptance |
| A-3 | Confirm readiness to commission :8:8 consuming this package per §5 R-1..R-2 (no successor work package is opened by this determination — commission §11) |

*End of D-9.*
