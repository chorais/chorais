# ECOS-F:8:2 — D-4 Discovery-Prohibition Verification

> Work unit: **ECOS-F:8:2** — Discovery Candidate-Set Consumption.
> Commission: **AUTHORITY-ECOS-F-8-2-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-2-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE). Tranche: ECOS-F:8. Date: 2026-11-27.
>
> **CONSUMPTION/SPECIFICATION RECORD — IMPLEMENTS NO CODE.** This
> deliverable creates no discovery runtime and no discovery grammar and
> amends no doctrine. It is a verification record only: commission D-4
> requires demonstrating **continued compliance with ADR-0156
> prohibitions**. Nothing is changed by this verification.

---

## 1. Method

Each ADR-0156 prohibition (and the estate-level discovery exclusion) is
restated with its locator, then verified against the :8:2 consumption
specification (D-1), the consumption contract (D-3), the surface
classification (D-2) and the :8:1 realised invariant set (D-6). Results
are **PRESERVED**, **VIOLATED**, or **NOT-ENGAGED (PRESERVED)**. The
verification is fail-closed: any evidential gap defaults to flagged,
never to pass. Verdicts below were reached by direct inspection of every
cited source.

## 2. Prohibition verification

| # | Prohibition (source, verbatim) | Verification evidence | Result |
|---|---|---|---|
| V-1 | "Discovery produces: candidate sets. Discovery never produces: interpretations, value copies, resolution outcomes" — ADR-0156 D-1 (L220–222) | D-1 CS-1/CS-2/CS-5; D-3 S-1/PA-1; paths P-1..P-6 keep outputs as candidate sets/typed references | **PRESERVED** |
| V-2 | "Discoverable-but-not-visible: PROHIBITED — fail-closed everywhere" — ADR-0156 D-2 (L245–248) | No visibility/discoverability surface created or touched (D-2 §4); no visibility semantics consumed or authored | **NOT-ENGAGED (PRESERVED)** |
| V-3 | Candidate discipline: "never selects, resolves or admits" — ADR-0156 D-3 (L285–287) | D-1 CS-3 (promotion only via admission, INV-8-11) and CS-10 (resolution only via seam, M6-7); discovery never resolves (ADR-0156 D-1) | **PRESERVED** |
| V-4 | "no trust or governance evaluation" in discovery — ADR-0156 D-3 (L288) | D-3 PA-7 consumed unchanged; consumer side: INV-8-8 (no trust content in provenance), INV-8-16 (no governance effect) | **PRESERVED** |
| V-5 | "NO EXPRESSION GRAMMAR IS ADOPTED … grammar question is ROUTED" — ADR-0156 D-5 (L334–337) | No grammar authored or adopted anywhere in :8:2 (D-1 §7; D-3 §6); nothing persisted in expression form (INV-8-19) | **PRESERVED** |
| V-6 | "Filter widening is prohibited (XB-4)" — ADR-0156 D-6 (L358) | D-1 CS-4; D-3 S-4; :8:0 D-5 §2.2 (understanding never widens a candidate set) | **PRESERVED** |
| V-7 | "NO NEW FAILURE CLASSES" — ADR-0156 D-7 (L367–369); ADR-0157 D-8 (L428–430) | D-3 §4: all violation classes classify through FR-CAN-1 (FF-1/FF-2/FF-4/FF-9); no new class introduced | **PRESERVED** |
| V-8 | Discovery surface = execution scope; no new surface class — ADR-0156 D-9 (L432–441) | D-2 S-7: the Understanding Event executes no discovery pipeline stage and creates no surface class | **PRESERVED** |
| V-9 | "VISIBILITY POLICY GRAMMAR: ROUTED … no grammar is adopted" — ADR-0156 D-10 (L485–487) | No visibility policy authored; territory untouched (D-2 §4; RC-4 bar held) | **NOT-ENGAGED (PRESERVED)** |
| V-10 | Naming-divergence conformance observation — ADR-0156 D-9 (L443–449): "NO implementation change is authorised" | No implementation change made; observation carried unchanged (D-2 §3 item 4) | **PRESERVED** |
| V-11 | Estate exclusion: "no remote registry consultation, no federation runtime, no discovery runtime and no registry consultation subsystem is introduced" — register.yaml Revision 14 changelog (L49–51) | The class and this consumption specification add no discovery runtime; seam declaration confirms the certified estate posture (S-5, D-2) | **PRESERVED** |

## 3. Estate-level verification (Revision 14 evidence; C-3)

Verified directly against the certified Lattice estate, read-only:

- `lattice/contracts/register.yaml` L29: `revision: 14`; changelog
  L43–69 records Revision 14 as machinery-level declaration only — no
  field or class contract change — with resolution under RG-1 exactness
  (L52–56) and revisions 1–13 remaining supported for persisted records
  (L68–69). The :8:2 specification is Revision 14-compatible: it adds no
  contract, field or class requirement against the register.
- `lattice/internal/registryseam/seam.go`: `RegisterRevision = 14`
  (L52–58) with construction refusing any other revision (L177–192);
  outcomes are "conditions, never records: the seam persists nothing,
  emits nothing and grants nothing" (L139–143); unresolved registry
  designations fail typed FF-4 with exactness ("scope never widens",
  L367–373). This is the certified resolution endpoint the consumption
  posture defers to (CS-10) — evidence that discovery-side resolution
  remains structurally unnecessary and prohibited.
- **AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01** (session-log §17):
  Revision 14 confirmed the governing register baseline for successor
  ECOS work; RC-1 CLOSED. All :8:2 evidence is read against that
  baseline; no baseline selection was made by this work package.

## 4. Verdict

**All eleven verified prohibitions PRESERVED; zero violations; zero
items patched around.** The consumption specification strengthens the
prohibition surface (it converts the prohibitions into consumer
obligations with typed failure semantics) without altering any discovery
semantics. Evidence pointers: V-1 → AC-8-2-2/AC-8-2-4; V-3 → AC-8-2-3;
V-5 + INV-8-19/8-20 → AC-8-2-5.

*End of D-4.*
