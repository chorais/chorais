# ECOS-F:8:5 — D-8 Certification Mapping Package

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable maps the work unit's replay findings to **M6-10**, the
> **CP4-C1..CP4-C8 floor**, and the **Understanding Capability
> Extension** — under the consumed certification posture: **CP-4
> Certified Estate + Understanding Capability Extension = ECOS-F:8
> Certification Target; no new certification family; no CP-5** (:8:1
> D-7 preamble, DI-A/AD-10). It constructs no runtime replay machinery
> and no implementation; it amends no doctrine, no ADR, no certification
> family, no replay obligation, and no B-1..B-5 rule; it persists no
> trust verdict and introduces no trust state (commission §7). DP-5-1..
> DP-5-5 are consumed as governing dependencies without reinterpretation.
> Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

Commission §6 D-8 (L232–242): map findings to **M6-10**, **CP4-C1..
CP4-C8**, and the **Understanding Capability Extension**. Serves
**AC-8-5-9** (with D-7), **AC-8-5-10** (no accepted baseline weakened),
**S-9** (certification mapping complete), and **S-10** (successor
assembly can consume outputs without ambiguity).

## 2. Certification posture consumed (unchanged)

- **DI-A shape**: CP-4 Certified Estate + Understanding Capability
  Extension = the ECOS-F:8 Certification Target; **no new certification
  family or boundary** (:8:1 D-7 preamble; :8:0 D-7 §3).
- **CP4-C1..CP4-C8 remain the floor**, re-demonstrated beneath the
  extension at :8:8; the extension must not disturb any floor claim
  (:8:1 D-7 §2).
- **M6-1..M6-10 are the milestone evidence set** (DI-B verbatim,
  :8:1 D-7 §1); this work unit is the evidence work unit for the
  **replay half of M6-10** and holds continuity obligations for
  M6-2, M6-7, M6-8 and M6-9 (DP-5-5).
- Evidence grades: this package is **specification-grade**; behavioural
  demonstration is a recorded obligation feeding :8:8/:8:V-01 (:8:7 D-5
  §2 grade discipline, consumed).

## 3. Mapping to M6-10 and continuity milestones

| Milestone | This work unit's contribution | Evidence | Grade |
|---|---|---|---|
| **M6-10** Deterministic Replay + Engram Boundaries demonstrated and certified | **Replay half**: obligations defined and validated (D-1..D-6); evidence model established (D-7 E-1..E-5); failure model typed and fail-closed (D-6). Engram half: **not touched** — :8:6 via DP-6 (D-7 §6) | D-1..D-7; DP-5-5-a..e | Specification; demonstration = :8:5/:8:8 obligation |
| M6-2 Understanding production is deterministic | R-1/INV-8-22 byte-identity model and comparison semantics (D-1 §6 P-4; D-2 §8) | D-2; DP-5-5-a | Specification |
| M6-7 Resolution exclusively through the Registry Seam | Replay-time re-resolution at Revision 14 (D-3) — continuity with :8:7's specification | D-3; DP-5-5-b; `seam.go` L54–57 | Specification |
| M6-8 Trust Layer-B only, evaluated at use, never cached/propagated | Replay-time re-evaluation with verdict discard, zero trust state (D-5) — continuity with :8:7 | D-5; DP-5-5-c | Specification |
| M6-9 Provider equivalence preserved | Provider-independence evidence category (D-7 E-5; INV-8-24) | D-7 §3 E-5; DP-5-5-e | Specification |
| M6-4 (supporting) | CR-5 monotonicity preserved under replay (D-4 §5) | D-4 | Specification |

## 4. CP4-C1..CP4-C8 floor mapping

Floor definitions consumed as ratified at the Charter Approval
Determination (CC-1/ASP-1 disposition; definitions per
`ECOS-F-7-charter-evaluation-d2-cp4-evaluation.md` L26–41). Per :8:1
D-7 §2, the floor is re-demonstrated beneath the extension; this table
fixes each floor claim's contact with replay obligations — none is
weakened (AC-8-5-10):

| Floor claim | Replay contact | Posture |
|---|---|---|
| **CP4-C1** Knowledge execution realised | Replay re-executes knowledge-consuming understanding production over pinned inputs (R-1/R-2) | Extension contact only; execution machinery untouched; replay adds no execution capability |
| **CP4-C2** Determination correctness verified | No contact — the artefact produces no determinations (AD-3; INV-8-16) and replay produces no governance effect (INV-8-25) | Absence-guaranteed; replay strengthens the absence surface |
| **CP4-C3** Trust consumption certified | Replay re-evaluates Layer B at replay-time use points with zero trust state (RP-5/RP-6; D-5) — the same lifecycle CP4-C3 certifies | Consumed, never altered; replay is additional evidence of the same posture |
| **CP4-C4** Governance-boundary verification | Replay refusal/mismatch paths never mutate artefact, chain or register (DP-5-4-e); no governance effect (INV-8-25) | Strengthened: fail-closed boundary behaviour now typed for replay too |
| **CP4-C5** CP-1/CP-2/CP-3 floor revalidation | No contact — replay creates no persistence, behaviour or discovery machinery beyond evidence records, which enter through admission | Unchanged |
| **CP4-C6** Provider and restart certification | Provider independence of replay (R-3/INV-8-24; M6-9 continuity) and round-trip byte-identity of persisted evidence (R-5) | Re-demonstrated with the extension in place (E-5) |
| **CP4-C7** Evolution-candidate certification | No contact — replay creates no evolution machinery; the artefact carries none (INV-8-17) | Unchanged; IA-08 ownership untouched |
| **CP4-C8** Repository truth inspection | Replay evidence records, once admitted, are repository-truth subjects; replay comparison is digest-based and inspectable (D-2 §8) | Re-demonstrated including replay evidence records |

**No new certification family, no CP-5.** Every mapping above resolves
into the existing CP-4 lineage and the Understanding Capability
Extension's E-5 claim group; nothing here creates a family, a boundary,
or a certification point (:8:1 D-7; :8:0 D-7 §3).

## 5. Understanding Capability Extension mapping

The extension comprises five claim groups (:8:1 D-7 §3). This work unit
realises the **E-5 replay half** and holds continuity obligations
elsewhere:

| Claim group | This work unit's element | Evidence work units |
|---|---|---|
| E-1 Class realisation | Consumed unchanged — replay operates on the realised class; no class element amended | :8:1, :8:8 |
| E-2 Admission integration | Consumed unchanged — replay evidence records, if persisted, enter through admission (:8:0 D-7 §4) | :8:3, :8:8 |
| E-3 Provenance carriage | Consumed unchanged — CR-5 preserved under replay (D-4 §5) | :8:4, :8:8 |
| E-4 Discovery + resolution consumption | Consumed unchanged — replay re-resolves through the seam at Revision 14 (D-3) | :8:2/:8:7, :8:8 |
| **E-5 Replay + boundary certification** | **Replay half realised here**: replay demonstrations (M6-2/M6-10) per D-7; boundary half remains :8:6 (DP-6-5) | **:8:5** (this), **:8:6**, :8:8 assembly, :8:V-01 validation |

## 6. Findings carried into certification (from D-1..D-7)

| # | Finding | Certification effect |
|---|---|---|
| F-1 | Replay reproduces artefact + provenance carriage byte-identically; trust verdicts are structurally excluded from the determinism surface (RP-1..RP-6; DP-5-3) | M6-10 replay-half claim is well-formed without any trust-state claim — the two halves of the governing sentence separate cleanly |
| F-2 | Registry Seam resolution requirements are reused unchanged; resolution is deterministic under RG-1 at Revision 14, making replay of resolution-bearing paths well-defined | M6-7 continuity holds at replay; E-2 corpus well-defined |
| F-3 | CR-5 monotonicity is preserved trivially (replay never touches the original chain) and strongly (the replayed chain must be structurally identical) | M6-4 continuity holds; no repair path exists to certify against |
| F-4 | All five replay failure classes are typed, fail-closed, conditions-not-records, owned through the consumed precedence laws with no new class | C-5 holds at the replay layer; E-4 evidence category well-defined |
| F-5 | The M6-10 evidence model is complete for the replay half (E-1..E-5) with the Engram half interfaced, not redefined | AC-8-5-9; S-10 — :8:8 can assemble without ambiguity |

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-9 (mapping half) | **PASS** (with D-7) | §3–§5 — M6-10, floor, and extension mappings complete |
| AC-8-5-10 No accepted ECOS-F:8 baseline is weakened | **PASS** | §2 posture consumed unchanged; §4 floor table — no floor claim disturbed; all accepted :8:0/:8:1/:8:2/:8:3/:8:4/:8:7 outputs consumed by reference only |
| S-9 Certification mapping complete | **PASS** | §3–§6 |
| S-10 Successor assembly can consume without ambiguity | **PASS** | §5 E-5 row + §6 findings; D-7 §5 completion model |

*End of D-8.*
