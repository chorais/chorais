# ECOS-F:8:6 — D-8 Certification Mapping Package

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission §6 **D-8** by mapping this work unit's
> findings to **B-1..B-5**, the **M6 obligations**, the **CP4-C1..CP4-C8
> floor** and the **Understanding Capability Extension**. It creates no
> Engram capability, no Engram persistence and no Engram governance
> mechanism; it opens **no new certification family** and proposes
> **no CP-5**; it does not redefine Understanding, replay, trust,
> provenance or Registry Seam behaviour; it introduces no
> authority-granting semantics; it amends no ADR, no D-CON register and
> no B-1..B-5 rule (commission §7). DP-6-1..DP-6-5 are consumed exactly
> as adopted (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8); the :8:1 D-7 mapping
> matrix is consumed, never reinterpreted. Replay concerns are settled by
> AUTHORITY-ECOS-F-8-5-REVIEW-01 and consumed, never governed (commission
> §10). Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Deliverable definition

Commission §6 D-8 (L212–221): a **Certification Mapping Package**
mapping findings to *B-1 through B-5, M6 obligations, CP4-C1..CP4-C8
floor, Understanding Capability Extension*. Acceptance criteria served:
**AC-8-6-9** (certification mapping package is complete), **S-8**
(certification mapping completed), and the successor-consumability
posture of **S-9**. Common criteria served: C-1 (no accepted baseline
weakened — the floor is consumed unchanged), C-2 (DP-6-5 consumed).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| :8:1 D-7 §1 | M6-1..M6-10 milestone rows (DI-B verbatim); M6-10 spans :8:5 + :8:6 | `ECOS-F-8-1-d7-certification-mapping-matrix.md` §1 |
| :8:1 D-7 §2 | CP4-C1..CP4-C8 floor obligations with the class's extension contacts and postures | `ECOS-F-8-1-d7-certification-mapping-matrix.md` §2 |
| :8:1 D-7 §3 | Understanding Capability Extension claim groups E-1..E-5; E-5 = "Replay + boundary certification … :8:5, :8:6" | `ECOS-F-8-1-d7-certification-mapping-matrix.md` §3 |
| DP-6-5 | The boundary-claim rows and required certification evidence | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 L132–146 |
| D-7 of this work unit | The B-1..B-5 evidence model (EB-1..EB-8) — the object being mapped | `ECOS-F-8-6-d7-b1-b5-evidence-model.md` §4 |
| :8:5 D-8 (accepted) | Mapping-package pattern: lineage containment, no floor disturbance, assembly interface | `ECOS-F-8-5-d8-certification-mapping-package.md` |

## 3. Mapping to B-1..B-5

Both governing labellings are consumed as a union (D-7 §3; divergence
RC-8-6-1 routed to CR-3, never resolved here). Under either labelling,
the mapping is total:

| B-label (both texts) | :8:6 finding(s) | Evidence element (D-7 §4) |
|---|---|---|
| Construction separation / boundary integrity (AD-4 B-1; DP-6-5 B-1) | D-1 boundary specification; D-2 IP-1/IP-6 permitted, IX-1/IX-8 prohibited; D-6 BV-1/BV-9 | **EB-1** |
| Consumable-without-conferral (AD-4 B-2) | D-2 IP-1; D-5 RF-B1/RF-X6; D-6 BV-3 | **EB-3** |
| No governance effect (DP-6-5 B-2; AD-4 B-3) | D-2 IX-2 prohibited; D-3 §4 (no trust outcome written); D-6 BV-2 | **EB-2** |
| Replay/boundary separation (DP-6-5 B-3) | D-2 IP-5/IX-7; D-6 BV-8; shared seam INV-8-25 with :8:5 | **EB-4** |
| Typed references only (AD-4 B-4) | D-5 §3–§5 (RF-A/RF-B/RF-X); D-6 BV-6/BV-7 | **EB-5** |
| Trust boundary integrity (DP-6-5 B-4) | D-3 §3–§5 (T-P/T-X); D-6 BV-4/BV-5 | **EB-6** |
| Provenance boundary integrity (DP-6-5 B-5) | D-4 §3–§5 (PT/PL/PC); D-6 BV-10/BV-11/BV-12 | **EB-7** |
| Ambiguity routing (AD-4 B-5) | D-6 §5–§6 (EC/CC); routed concern RC-8-6-1 | **EB-8** |

## 4. Mapping to M6 obligations

| Milestone | :8:6 contact | Evidence |
|---|---|---|
| **M6-3** — Understanding Artefact realised and certified (no governance effect) | This work unit is the boundary-realisation half: the artefact's no-governance-effect posture is demonstrated at the boundary (EB-2, EB-3); the artefact class itself was realised in :8:1 | D-2 §5; D-7 EB-2/EB-3; :8:1 D-7 §1 |
| **M6-7** — Registry Seam consumption certified (typed references resolved at use) | D-5 extends the M6-7 posture to boundary-side use points: FF-4-only resolution at Revision 14, designation ≠ grant, no persisted outcomes | D-5 §3–§6; D-7 EB-5; `seam.go` L54–57, L139–143 |
| **M6-8** — Trust consumption certified | D-3 extends the trust posture to the boundary: Layer-B-only, zero propagation, evaluation-only-at-use | D-3 §3–§5; D-7 EB-6 |
| **M6-10** — Deterministic Replay + Engram Boundaries demonstrated and certified | **Engram half defined here** (EB-1..EB-8); replay half consumed from :8:5 (E-1..E-5); M6-10 completes only with both halves assembled by :8:8 | D-7 §4, §6; :8:5 D-7 §3, §6 |

No other M6 row is touched by this work unit; consumed rows are
unchanged (C-1).

## 5. Mapping to the CP4-C1..CP4-C8 floor

The floor is consumed verbatim from :8:1 D-7 §2; :8:6's contacts are
confirmations, never alterations:

| Floor claim | :8:6 contact | Posture |
|---|---|---|
| CP4-C1 Knowledge execution realised | Artefact consumes knowledge surfaces read-only (R-C1); boundary adds no execution machinery | Unchanged |
| CP4-C2 Determination correctness verified | The artefact produces no determinations; at the boundary it exercises none either (B-3; INV-8-16) | Absence-guaranteed; re-demonstrated (EB-2) |
| CP4-C3 Trust consumption certified | Boundary-side trust posture: Layer-B-only, zero propagation (INV-8-26..8-29) | Consumes; never alters (EB-6) |
| CP4-C4 Governance-boundary verification | **Primary :8:6 contact**: boundary invariants I-D are the extension's boundary evidence | Strengthened by EB-1..EB-8 without alteration of the floor |
| CP4-C5 CP-1/CP-2/CP-3 floor revalidation | No contact — the boundary specification adds no persistence, behaviour or discovery machinery | Unchanged |
| CP4-C6 Provider and restart certification | Provider independence untouched at the boundary; replay-path posture consumed from :8:5 | Re-demonstrated with the extension in place |
| CP4-C7 Evolution-candidate certification | The artefact carries no evolution machinery (INV-8-17); consumption mutates nothing (BV-9) | No contact; IA-08 ownership untouched |
| CP4-C8 Repository truth inspection | Boundary-evidence records, once persisted, are repository-truth subjects admitted through the pipeline (D-7 §5 item 3) | Re-demonstrated including evidence records |

## 6. Understanding Capability Extension

| Claim group | :8:6 contribution | Disposition |
|---|---|---|
| E-1 Class realisation | None new (class realised in :8:1); boundary invariants confirm it | Consumed |
| E-2 Admission integration | None new; admission-time refusal of BV-1-class constructs confirmed | Consumed |
| E-3 Provenance carriage | D-4 boundary transitions (read-only, extend-only, FF-9) extend the carriage posture to the boundary | Extends E-3's evidence surface |
| E-4 Discovery + resolution consumption | D-5 boundary-side reference posture (FF-4-only, Revision 14, no persistence) extends the M6-7 posture | Extends E-4's evidence surface |
| **E-5 Replay + boundary certification** | **The Engram half of E-5 is completed by this work unit** (EB-1..EB-8, D-7); the replay half was completed by :8:5 (E-1..E-5 of :8:5 D-7) | **:8:6's E-5 contribution — mapped, not redefined** |

**Lineage containment:** every :8:6 certification claim resolves within
the existing CP-4 lineage and the Understanding Capability Extension's
E-1..E-5 claim groups. **No new certification family** is created;
**no CP-5** is proposed or implied; no floor claim is disturbed (C-1).
The label-divergence handling in D-7 §3 adds no certification family
either — it is evidence-coverage union, not new doctrine (RC-8-6-1
routed).

## 7. Evidence assembly interface (:8:8 / :8:V-01)

- :8:8 assembles the **boundary corpus** (EB-1..EB-8 per D-7 §5
  requirements) alongside the **replay corpus** (E-1..E-5 per :8:5 D-7
  §4) into the M6-10 evidence set — distinct obligations, distinct
  corpora, one milestone (:8:5 D-7 §6; D-7 §6).
- :8:V-01 validates the assembled evidence against the specification-
  grade claims of D-1..D-8 of both work units (commission §11).
- Certification finality remains with authority acceptance; neither
  this package nor the corpora constitute behavioural certification
  (D-7 §6 completion model).

## 8. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-9 Certification mapping package is complete | **PASS** | §3 (B-1..B-5 total under both labellings), §4 (M6), §5 (CP4 floor), §6 (Extension + lineage containment), §7 (assembly interface) |
| S-8 Certification mapping completed | **PASS** | §3–§7 |
| S-9 Successor certification assembly can consume outputs without ambiguity | **PASS** | §7 — corpus identities, production requirements and grade boundaries are explicit |
| C-1 No accepted baseline weakened | **PASS** | §2, §5 — floor and matrix consumed verbatim; nothing amended |
| C-2 DP-6-5 consumed without reinterpretation | **PASS** | §3 — both texts' rows mapped verbatim as a union |

*End of D-8.*
