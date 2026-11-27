# ECOS-F:8:6 — D-9 Authority Recommendation Package

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable packages the work unit's boundary findings, unresolved
> concerns, certification posture and readiness recommendation for
> **ECOS-F:8:8** (Certification Evidence Assembly) and **ECOS-F:8:V-01**
> (Independent Validation). It is advisory: authority determination
> remains external to this work unit. It creates no Engram capability,
> no Engram persistence and no Engram governance mechanism; no
> implementation; it amends no doctrine, no ADR, no D-CON register and
> no B-1..B-5 rule; it persists no trust verdict and introduces no trust
> state (commission §7). DP-6-1..DP-6-5 are consumed as governing
> dependencies without reinterpretation. Semantic-only specification: no
> serialisation format is adopted (ADR-0157 D-11; routed concern RC-3,
> :8:1 D-8).

---

## 1. Deliverable definition

Commission §6 D-9 (L222–231): an Authority Recommendation Package
containing **boundary findings, unresolved concerns, certification
posture, and readiness recommendation**. Serves **S-9** (successor
certification assembly can consume outputs without ambiguity), **S-10**
(no settled authority determination is reopened), and the successor
direction (commission §11 L382–408: :8:8, then :8:V-01; no successor
work package opened by this determination).

## 2. Boundary findings

| # | Finding | Basis |
|---|---|---|
| **F-8-6-1** | The Understanding–Engram boundary is formally characterised without new machinery concepts: the boundary locus sits between the Understanding Artefact and (optional) Engram Construction in the ratified sequence (Understanding Event → Results/Candidates/Signals → artefact → Engram Construction → Engram Candidate → Governance → Engram); the hand-off is a **consumption event, not a lifecycle transition**; the artefact is immutable under consumption | D-1 §3–§5; AD-4; :8:0 D-6 §3 |
| **F-8-6-2** | The interaction taxonomy is complete and closed: six permitted classes (IP-1..IP-6, each preserving B-1..B-5), eight prohibited classes (IX-1..IX-8), five neutral adjacencies (IN-1..IN-5); every permitted interaction operates through typed references, read-only carriage and consuming-side evaluation only | D-2 §4–§6 |
| **F-8-6-3** | Trust interacts with the boundary only as consuming-side Layer-B evaluation: zero propagation, zero storage (record or cache), evaluation-only-at-use, Layer-A absence — no trust state crosses in either direction | D-3 §3–§5; DP-6-2-a..e; INV-8-26..8-29 |
| **F-8-6-4** | Provenance crosses as carriage only, and the crossing is provenance-neutral: the chain does not change across a lawful crossing; evaluability continuity and FF-9 fail-closed apply at every receiving domain; no repair-by-consumption exists | D-4 §3–§5; DP-6-3-a..d; CR-5 |
| **F-8-6-5** | Registry references interact with the boundary only as deterministic-in-intent designations resolved at use through the seam at Revision 14: designation ≠ grant at every boundary; FF-4-only resolution failure; no persisted locators, cached outcomes or remote consultation — verified against the lattice estate at certified commit `68f3ae6` | D-5 §3–§6; DP-6-4-a..d; `register.yaml` L420–468; `seam.go` L54–57, L108–113, L139–143 |
| **F-8-6-6** | The boundary-violation catalogue is complete and closed (BV-1..BV-12): every prohibited crossing realises through the accepted class set under the consumed precedence laws — **no new failure class**; escalation and CR-3 conditions are typed and fail-closed, with escalation never executing the prohibited crossing | D-6 §3–§6; :8:7 D-4; :8:5 D-6 FM-1..FM-5; DP-6-2-e |
| **F-8-6-7** | The B-1..B-5 evidence model is complete for the Engram half of M6-10: eight evidence elements (EB-1..EB-8) covering the **union** of the AD-4 ratified rule text and the DP-6-5 boundary-claim rows, with production requirements and an interface to :8:5's E-1..E-5 via the shared seam INV-8-25; M6-10 completes only when both halves' corpora are assembled | D-7 §3–§6; DP-6-5 |
| **F-8-6-8** | Certification mapping resolves entirely within the existing CP-4 lineage and the Understanding Capability Extension's E-1..E-5 claim groups — no new certification family, no CP-5, no floor claim disturbed; the primary floor contact is CP4-C4 (governance-boundary verification), strengthened, not altered | D-8 §3–§6 |
| **F-8-6-9** | Routing discipline was exercised as doctrine requires: the one constitutional divergence encountered (RC-8-6-1) was routed to D-CON-1 CR-3 with fail-closed posture held, never resolved locally | D-6 §6 CC-2; D-7 §3; D-9 §3 |

## 3. Unresolved concerns

| Concern | Disposition |
|---|---|
| **RC-8-6-1 (new, this work unit)** — boundary-claim labelling divergence: DP-6-5's five boundary-claim rows (`ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 L132–146) assign B-1..B-5 to boundary-integrity subjects (artefact/Engram integrity; no governance effect; replay/boundary separation; trust integrity; provenance integrity), while the AD-4 ratified rule text assigns the same labels to the artefact's behavioural prohibitions (never constructs; consumable without conferring authority; no governance authority; typed references only; ambiguity routes to Authority review). Both texts are binding and both were consumed verbatim; consuming both as a union is determinate for evidence purposes (D-7 §4), but which labelling governs future B-rule citations is a constitutional question | **Routed to D-CON-1 CR-3** per BP-5/B-5 — never resolved locally; no reinterpretation of either text; fail-closed posture held throughout; the union coverage makes :8:8/:8:V-01 consumption unambiguous pending disposition |
| Standing routed concerns **RC-2..RC-6** remain routed and were not proceeded against; **RC-1** remains CLOSED (Revision 14 governing baseline — verified in D-5 §6); **RC-3** (serialisation format) remains routed — all deliverables are semantic-only | :8:1 D-8 register; commission §7; C-6 |
| Any future boundary-classification ambiguity (a construct not determinately artefact-side or Engram-side under AD-2/AD-3) is **pre-routed to D-CON-1 CR-3** rather than resolved locally, per the catalogue's CC conditions | D-6 §6; governing discipline |

The AN-2 bar (AC-08-2/ADR-C11 territory — discovery materialisation,
visibility scope, retrieval ranking, discoverability policy) was not
approached at any point (C-6). No discovery grammar or runtime, no
provider onboarding, and no RE-EVALUATE machinery exists anywhere in
these deliverables.

## 4. Certification posture

- **Posture**: the Engram Boundary is formally characterised and the
  interaction taxonomy, trust/provenance/reference interaction models,
  violation catalogue, B-1..B-5 evidence model and certification mapping
  are complete at specification grade (AC-8-6-1..AC-8-6-9 assessed PASS,
  execution record §7); the closure-critical sequence for ECOS-F:8 is
  complete on the specification side (commission §11).
- **Grade boundary (explicit non-claim)**: behavioural boundary
  certification finality remains with **ECOS-F:8:8** (evidence assembly),
  **ECOS-F:8:V-01** (independent validation), and **authority
  acceptance**. This work unit claims no executed boundary demonstration,
  no observed violation refusal, no observed FF-4/FF-9/FF-10 condition at
  a boundary use point, and no observed consumption event — all
  behavioural evidence is a recorded obligation (D-7 §4–§5; D-6 §3).
- **M6-10 Engram half**: defined (EB-1..EB-8); the replay half is
  consumed from :8:5 unchanged; the halves join only at :8:8 assembly
  (D-7 §6; commission §10).
- **No baseline weakened**: every accepted ECOS-F:8 output was consumed
  by reference; none amended, reclassified or weakened (AC-8-6-10; C-1).

## 5. Readiness recommendation

| # | Recommendation | Target |
|---|---|---|
| R-1 | Proceed to **ECOS-F:8:8 Certification Evidence Assembly** consuming, as mandatory inputs: D-1..D-8 of this work unit, the DP-6 mappings, and the :8:5 deliverables (E-1..E-5 replay corpus); assemble the EB-1..EB-8 boundary corpus alongside the replay corpus into the M6-10 evidence set | :8:8 |
| R-2 | Require the :8:8 boundary corpus to meet the D-7 §5 production requirements verbatim (certified-grade re-realisation, round-trip evidence identity, admission for persisted evidence, corpus sufficiency categories, zero trust content, evidence-is-conditions discipline, CR-9 classification) | :8:8 |
| R-3 | Treat zero-authority-flow-at-consumption (EB-3) and the fail-closed violation paths (BV-1..BV-12 refusals) as mandatory demonstration targets, not optional coverage | :8:8/:8:V-01 |
| R-4 | Subject the assembled M6-10 evidence (both halves) to **ECOS-F:8:V-01 Independent Validation** before tranche closure; validation scope includes the specification-grade claims of both work units and their behavioural witnesses | :8:V-01 |
| R-5 | Hold certification finality with the Authority: tranche closure should require :8:8 assembly complete, :8:V-01 validation returned, and both M6-10 halves present — neither half standing in for the other. **RC-8-6-1 should be disposed at CR-3 before or during :8:8**, so that B-rule citations in the assembled evidence are unambiguous | Tranche closure / CR-3 |

**Readiness determination (advisory):** the accepted Understanding
Services estate plus this work unit's outputs give :8:8 an unambiguous,
complete input set for the Engram half of M6-10 (S-9 satisfied). The
only open item is RC-8-6-1 — routed, non-blocking for corpus production
(union coverage is determinate), and recommended for CR-3 disposition
per R-5.

## 6. Authority disposition requested

| # | Disposition sought |
|---|---|
| A-1 | Accept D-1..D-8 as the Engram-boundary specification and B-1..B-5 (M6-10 Engram-half) evidence model for ECOS-F:8 |
| A-2 | Note the explicit non-claim (§4) and hold behavioural boundary certification finality for :8:8/:8:V-01/authority acceptance |
| A-3 | Confirm readiness to commission :8:8 consuming this package per §5 R-1..R-2, and route **RC-8-6-1** to D-CON-1 CR-3 for authority disposition per §5 R-5 (no successor work package is opened by this determination — commission §11) |

*End of D-9.*
