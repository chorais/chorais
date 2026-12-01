# ECOS-F:11:2 — D-5: Verification Obligations

> Work unit: ECOS-F:11:2 — Repository Capability Specification, executed
> under **AUTHORITY-ECOS-F-11-2-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Deliverable: D-5 Verification Obligations.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: specification-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-2-REVIEW-01.

## 1. Scope and Mandate

This deliverable defines the normative verification obligations for the
F:11 specification estate: what must be demonstrated, in which evidence
class, before M-11 can be considered. It binds the realised estate to
the programme's governing doctrine: **repository truth first, fail
closed by default, verification before certification, Implemented ≠
Validated** (ISR precedent, BC-11-1).

Verification activity itself is **not authorised** by this commission
(AD-11-2-2); this deliverable specifies the obligations that a future
Authority-commissioned verification work unit must discharge.

## 2. Evidence-Class Architecture (F:11)

Mirroring the accepted F:10 evidence-class pattern (EV-10-B/X/I/O),
F:11 defines four evidence classes. These are **evidence-class
names**, not a new certification family: certification continues to
extend **CP4-C1..CP4-C8** (CB-5).

| Class | Name | Content |
|---|---|---|
| EV-11-B | Golden evidence | Demonstrations that specified behaviour holds: update supersession chains, retirement discipline, general enumeration, pagination determinism, index rebuild equivalence, registry-mode conformance — exercised across all three providers |
| EV-11-X | Dark evidence | Fail-closed demonstrations: every refused behaviour (AR-8..AR-14) and invariant-violation attempt (INV-11-1..INV-11-10) executed and shown to fail closed with correct ET typing |
| EV-11-I | Integration evidence | End-to-end chains: admit → update → enumerate → paginate → retire → re-enumerate, across providers and across a restart boundary; registry-mode gating through the full chain |
| EV-11-O | Operational evidence | Operational-plane records of repository operations with non-assessment separation demonstrated (AUP-5/INV-11-10); repository-truth inspection lineage (CP4-C8 extension) |

## 3. Verification Targets (VT-11-*)

| Target | Verified property | Source requirements | Evidence class |
|---|---|---|---|
| VT-11-1 | Update supersession correctness — successor admission, total-order discipline, history retrievability, current-view resolution | UPS-1..UPS-10; INV-11-1/2/6 | EV-11-B (+X for refusals) |
| VT-11-2 | Retirement correctness — tombstone admission, terminal state, lineage completeness, absence conflation refused | DEL-1..DEL-10; INV-11-3/6 | EV-11-B (+X) |
| VT-11-3 | General enumeration correctness — class-agnostic listing, canonical order, read-only doctrine, retirement disclosure | GE-1..GE-14; INV-11-9 | EV-11-B (+X) |
| VT-11-4 | Pagination correctness — canonical-order cursors, determinism, bounds, page semantics | PAG-1..PAG-10; INV-11-9 | EV-11-B (+X) |
| VT-11-5 | Index discipline — derived-artefact posture, divergence fail-closed, rebuild equivalence, no authority extension | IDX-1..IDX-10; INV-11-4 | EV-11-B (+X for divergence; +I for rebuild) |
| VT-11-6 | Registry-mode conformance — revision/class gating, refusal atomicity, provider neutrality | RM-1..RM-12; INV-11-5 | EV-11-B (+X; +I for chain) |
| VT-11-7 | Three-provider equivalence — byte-comparable outcomes for identical populations and inputs | INV-11-7; UPS-10, DEL-9, GE-14, PAG-3, RM-10 | EV-11-B + EV-11-I (equivalence-standard comparison lineage) |
| VT-11-8 | Non-assessment separation — operational records never become assessment input without detectable typed violation | AUP-5; INV-11-10 | EV-11-X + EV-11-O |
| VT-11-9 | Single-node posture — no topology, replay recomputation or runtime drift introduced by any realised operation | CB-4; AUP-7; GE-13 | EV-11-I (restart-chain discharge, RC-11-*) |
| VT-11-10 | Cornerstone preservation — no certified-surface bypass, no trust/identity semantics, no governance-equivalent records | CB-6; AUP-3/AUP-6; CC-11-3 | EV-11-X (dark corpus) |
| VT-11-11 | Store-seam preservation — certified `Persist`/`Retrieve`/`Exists`/`Enumerate` semantics unchanged under the extended surface | CB-1; SSI-1 | EV-11-B (existing corpus re-execution; fixture regression) |
| VT-11-12 | Repository truth — register divergence resolves to the record; register-maintenance pathway is the only register-change path | CB-7; RM-6/RM-12 | EV-11-O (REGENERATION GATE + register-verify lineage) |

## 4. Obligatory Verification Content (VO-11-*)

| Req | Obligation | Content |
|---|---|---|
| VO-11-1 | Fixture corpus extension | Every specified semantic is exercised through the generated fixture corpus on all three providers — *new semantics cost fixtures, not providers* (TRANCHE-REFORMULATION-01 §3.4). Fixture generation follows the regeneration gate; hand-editing generated artefacts is prohibited. |
| VO-11-2 | Dark corpus completeness | The dark corpus exercises every refused behaviour in the AR matrix (D-4 §5) and every fail-closed invariant; 100% of dark obligations demonstrated fail-closed, correctly ET-typed, provider-uniform. |
| VO-11-3 | Equivalence demonstration | Cross-provider equivalence is demonstrated per the equivalence standard for every specified operation (pairwise and multi-baseline comparison lineage; ECOS-F:2:4 posture). |
| VO-11-4 | Restart-chain discharge | The recorded SD-1 restart chain re-runs on every store-semantics change — mandatory re-execution, never assumed (RC-11-*, D-6). Discharge evidence is part of EV-11-I. |
| VO-11-5 | Regression preservation | The pre-existing certification corpus (42-fixture lineage; three-provider agreement; regen/behaviour verify gates) re-executes clean on the extended seam (VT-11-11). |
| VO-11-6 | Atomic-refusal evidence | For each refused-input class, evidence shows the estate byte-identical before/after the refused attempt (INV-11-5). |
| VO-11-7 | Determinism evidence | Read-path determinism demonstrated by repeated execution: identical inputs → identical outputs (INV-11-9), including across process restart. |
| VO-11-8 | Repository-truth evidence | REGENERATION GATE and register-verify lineage execute clean; index rebuild equivalence demonstrated (IDX-7); divergence fallback demonstrated (IDX-2). |
| VO-11-9 | Non-assessment evidence | Operational records carry the non-assessment posture; an attempt to consume them as assessment input is demonstrated detectable and typed (SP-4 precedent pattern). |
| VO-11-10 | Evidence-class separation | EV-11-O artefacts remain operational-plane; no merging into certification estates without Authority-recorded routing (PB-11 precedent). |

## 5. Verification Gate Model

A future F:11 verification work unit is complete when:

1. All VT-11-1..VT-11-12 targets carry explicit PASS/FAIL/FINDING
   determinations at verification grade.
2. The dark corpus is complete (VO-11-2) — every refused behaviour
   demonstrated fail-closed.
3. Three-provider equivalence is demonstrated for every specified
   operation (VO-11-3).
4. The SD-1 restart chain has re-run and discharged on the realised
   store-semantics change (VO-11-4).
5. The pre-existing certification corpus re-executes clean (VO-11-5).
6. Evidence is assembled into EV-11-B/X/I/O without modification of
   the realised estate.

Verification never converts Implemented into Validated: independent
validation remains the sole mechanism (Implemented ≠ Validated).

## 6. Risk Linkage (act §9)

Verification obligations close the loop on the governing register:

| Risk | Verification closure |
|---|---|
| F11-R-2 | VT-11-11/VT-11-12 (seam + register preservation demonstrated) |
| F11-R-3 | VT-11-9/VT-11-10 (topology and cornerstone dark corpus) |
| F11-R-5 | VT-11-5/VT-11-12 + VO-11-8 (truth-first, rebuild, divergence) |
| F11-R-6 | VT-11-8 + VO-11-9/VO-11-10 (non-assessment, separation) |
| F11-R-7 | §5 gate model — no milestone claim before verification; M-11 determination structured in D-6 |

---
*End of D-5. PROVISIONAL pending AUTHORITY-ECOS-F-11-2-REVIEW-01.*
