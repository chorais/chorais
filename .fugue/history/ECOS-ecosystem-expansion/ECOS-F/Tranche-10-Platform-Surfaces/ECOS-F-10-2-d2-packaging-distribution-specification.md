# ECOS-F:10:2 — D-2: Packaging & Distribution Specification (PS-5 / PS-6)

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Sequence position: 2 of 5.
> **This deliverable discharges specification obligation SP-3
> (Repository-Truth Posture)** — adopted as mandatory by
> AUTHORITY-ECOS-F-10-1-REVIEW-01 RD-3. Discharge is claimed in §4 and
> cross-checked in the execution record.

## 1. Scope

Normative definitions of the **PS-5 Packaging Surface** (deterministic,
verifiable production of distributable artefacts of the validated estate)
and the **PS-6 Distribution Surface** (integrity-preserving movement of
packaged artefacts from build origin to deployment target with integrity
evidence).

PS-5 and PS-6 are distinct failure domains (:10:0 D-1 §3): conflating
them would place transport integrity inside artefact construction.

Governing constraints: **PB-12** (register and regeneration integrity),
**PB-10** (fail-closed), **PB-6** (replay and lineage preservation),
**PB-7** (single-node posture), **OC-3**, **OB-5**, risk **F10-R-5**
(primary tranche risk, MEDIUM-HIGH).

## 2. Interaction classification (C/S/X)

| Interaction | Class | Justification |
|---|---|---|
| Construction of artefacts from repository truth of the validated estate | **C** | Reads certified repository state; creates no capability semantics. |
| Receipt-side integrity verification | **C** | Read-only against received artefacts. |
| Distribution records / package provenance | **S** | Supplies operational-plane records only (PB-8, PB-11). |
| Transport modification, re-signing or re-derivation of artefact content | **X** | Prohibited (PB-12; X-5 posture). Artefacts are immutable in transit. |
| Packaging of capability states that are not certified | **X** | Prohibited by PS-5 must-not (:10:0 D-1 §3). |

## 3. Packaging requirements (PS-5)

| ID | Requirement | Anchor |
|---|---|---|
| PKG-1 | Packaging is **deterministic**: identical repository truth produces byte-identical artefacts. Reproducibility is demonstrated, not asserted (REGENERATION GATE precedent). | PB-12; M8-1 |
| PKG-2 | Packaging generalises the **REGENERATION GATE discipline** (`cmd/registergen -verify`, empty-diff, byte-reproducible CLI behaviour) to the packaged-estate plane. | PB-12; OC-3 |
| PKG-3 | A build (A-6, OP-CONFIG) **must pass the REGENERATION GATE with an empty diff** before any artefact is produced. A gate failure produces no artefact. | OC-3; PB-12 |
| PKG-4 | Artefact construction is **all-or-nothing**: no partial estate artefacts exist. An artefact is either the complete validated estate package or nothing. | F10-R-5 |
| PKG-5 | Every artefact carries **version provenance** for each packaged capability (estate identity, register revision lineage position). | PB-12 |
| PKG-6 | Package verification (A-7) is **read-only** and produces a verification record naming the artefact digest and gate result. | OC-3 |
| PKG-7 | Package provenance and verification records are **operational-plane records** (PB-8, PB-11); certification consumes certified extracts, never the plane itself. | PB-11 |
| PKG-8 | No artefact may embed secret or credential material (PB-2; X-3). | PB-2 |
| PKG-9 | No artefact may carry identity or federation semantics (F12-B territory; F10-R-10 flank). | PB-3, PB-7 |
| PKG-10 | Packaging introduces no execution topology: artefacts are single-node estate packages (SI-1; AE-3 — estate-relative naming awareness permitted, execution awareness prohibited). | PB-7 |

## 4. SP-3 — Repository-Truth Posture (mandatory section)

> **SP-3 (verbatim obligation, AUTHORITY-ECOS-F-10-1-REVIEW-01 RD-3).**
> The :10:2 packaging specification (PS-5/PS-6) shall include a
> repository-truth section defining: (a) the commit-state / cleanliness
> posture a build must verify before packaging; (b) mandatory recording
> of the REGENERATION GATE result and the Register Revision identity in
> every package provenance record (PB-12, OC-3); (c) the
> divergence-typed-failure behaviour when packaged truth and repository
> truth diverge (fail-closed, PB-10).

This section is that repository-truth section. **SP-3 discharge: YES.**

### 4.1 (a) Commit-state / cleanliness posture

| ID | Requirement | Anchor |
|---|---|---|
| RT-1 | A build must verify, before packaging, that the repository is **clean** (no uncommitted modifications to estate or register sources) at the recorded commit. | F10-R-5 |
| RT-2 | A build must **record the commit identity** it packaged from in the package provenance record. | OC-3 |
| RT-3 | A build against a dirty tree, a detached-head state without recorded lineage, or an unrecorded commit position produces **no artefact** (typed refusal). | PB-10 |

### 4.2 (b) Package provenance records

| ID | Requirement | Anchor |
|---|---|---|
| RT-4 | Every package provenance record **mandatorily names**: the REGENERATION GATE result (PASS/FAIL and diff status) and the **Register Revision identity** (currently lineage position of Revision 14) of the packaged truth. | SP-3(b); PB-12; OC-3 |
| RT-5 | The provenance record additionally names: commit identity (RT-2), artefact digest, build role (OP-CONFIG), and timestamp. | OC-7 |
| RT-6 | A package whose provenance record lacks the gate result or Register Revision identity is **unverifiable** and cannot be distributed or deployed. | PB-10 |

### 4.3 (c) Divergence-typed-failure behaviour

| ID | Requirement | Anchor |
|---|---|---|
| RT-7 | When packaged truth and repository truth diverge (re-derivation mismatch, digest mismatch, gate non-empty-diff), the failure is a **typed divergence failure** naming the divergence class — never a warning, never an auto-repair. | PB-10; F10-R-5 |
| RT-8 | Divergence is **fail-closed in both directions**: a divergent artefact cannot be distributed (build-side refusal) and cannot be accepted (receipt-side refusal, §5). | PB-10 |
| RT-9 | Divergence findings are operational records routed per OB-4 (A-14 posture); resolving divergence is an Authority-routed process matter, never an operator repair. | OB-4 |

**Gate-based note (F10-R-5 posture):** packaging-truth divergence is
verified by the REGENERATION GATE (a positive, gate-based check) rather
than by a dark test — carried unchanged from the ratified risk register
(F10-R-5 dark-test linkage "(gate-based, not dark)").

## 5. Distribution requirements (PS-6)

| ID | Requirement | Anchor |
|---|---|---|
| DST-1 | Distribution is **integrity-preserving transport only**: artefacts move unmodified from build origin to deployment target. | PB-12 |
| DST-2 | Every distribution act (A-8, OP-CONFIG) produces a **distribution record** naming origin provenance, artefact digest, target and timestamp. | OC-7 |
| DST-3 | Receipt-side verification is **mandatory**: a deployment target accepts an artefact only after digest verification against the distribution record and provenance verification against RT-4/RT-6. Unverified receipts are typed-refused. | PB-10; M8-1 |
| DST-4 | Distribution records are operational-plane (PB-8, PB-11). | PB-11 |
| DST-5 | Distribution introduces **no identity, discovery, trust-boundary, lineage or replay semantics between estates** — those are F12-B candidates and are excluded (E-8 family; F:12 mandate revision). Estate-relative addressing awareness is permitted; execution awareness is prohibited (AE-3). | PB-7; F:12 posture |
| DST-6 | No distribution path produces capability or authority mutation (PB-9/M8-11). | PB-9 |

## 6. Verification and evidence linkage

| Obligation | Served by |
|---|---|
| G-1 packaging reproducibility run (M8-1) | §3 PKG-1..PKG-4; §4 RT-1..RT-3 |
| DX-5 repository-truth vs artefact divergence dark test (M8-1, gate-based) | §4 RT-7..RT-9 (divergence typed-failure); gate is the enforcement surface |
| I-2 gate-through-distribution chain (M8-1) | §3 + §5: gate integrity from build origin to deployment receipt |
| VT-10-5 certified-state equivalence | §4 in full |
| O-2 provenance records | RT-4..RT-6; DST-2 |

## 7. Exclusions

- No build tooling, package format or transport implementation is
  produced here (:10:3 work).
- No capability state is packaged or redefined (PB-1).
- No namespace registration is made.
- No F:12 capability (snapshot distribution, sub-lattice consumption,
  sharding) is touched — E-6..E-9 exclusions remain binding.

*End of D-2.*
