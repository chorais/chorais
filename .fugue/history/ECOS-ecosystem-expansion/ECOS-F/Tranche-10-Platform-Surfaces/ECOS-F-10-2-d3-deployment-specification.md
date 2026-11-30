# ECOS-F:10:2 — D-3: Deployment Specification (PS-1)

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Sequence position: 3 of 5.

## 1. Scope

Normative definition of the **PS-1 Deployment Surface**: the mechanism by
which a validated, packaged estate instance is installed and initialised
in a target environment — single-node per **SI-1**.

Governing constraints: **SI-1** (single-node, carried as governing —
never restated or re-ratified here), **PB-7** (single-node posture),
**PB-5** (no certified-surface bypass), **PB-6** (replay and lineage
preservation), **PB-10** (fail-closed), **OC-5**, **OB-2**, **OB-5**,
risks **F10-R-9** (restart recomputation), **F10-R-10** (single-node
assumption erosion).

## 2. Interaction classification (C/S/X)

| Interaction | Class | Justification |
|---|---|---|
| Install/initialise a packaged estate instance against a Store seam and Registry state | **C** | Acts on already-certified packaged state; creates no capability semantics (A-1 posture). |
| Deployment verification (A-2) | **C** | Read-only against certified state. |
| Rollback (A-3) | **C** | Restores a prior certified packaged state; never rewrites capability state. |
| Deployment records | **S** | Operational-plane records only (PB-8, PB-11). |
| Recomputation of certified outcomes at deploy or restart | **X** | Prohibited (X-8; PB-6, OC-5). |
| Deployment creating runtime topology or multi-estate execution | **X** | Prohibited (SI-1; PB-7; X-9 flank). |
| Any path around certified surfaces to estate internals | **X** | Prohibited (X-9; PB-5, OB-5). |

## 3. Deployment model

| ID | Requirement | Anchor |
|---|---|---|
| DEP-1 | Deployment (A-1, OP-DEPLOY) installs a **single-node instance** of the packaged validated estate against a Store seam and Registry state. There is no multi-node, coordinated or distributed deployment form. | SI-1; PB-7 |
| DEP-2 | Deployment consumes **verified packaged state only**: the input artefact must satisfy DST-3 receipt verification and RT-6 provenance verifiability. Deployment of an unverifiable artefact is typed-refused. | PB-10; M8-1 |
| DEP-3 | Deployment acts on **already-certified capability state**; it never constructs, re-derives or re-validates capability semantics. | PB-1; F10-R-1 |
| DEP-4 | Deployment requires authenticated **OP-DEPLOY** legitimacy (OC-1) and produces an operational audit record (O-1) and a deployment record. | OC-1, OC-7 |
| DEP-5 | Deployment introduces **no execution topology**: no deployment parameter may name multiple execution targets, coordinators or peer estates. Estate-relative addressing awareness is permitted; execution awareness is prohibited (AE-3). | PB-7; F10-R-10 |
| DEP-6 | Environment placement is declarative and recorded; there is no ad hoc environment mutation outside recorded deployment acts. | PB-8 |

## 4. Deployment verification

| ID | Requirement | Anchor |
|---|---|---|
| DEP-7 | Deployment verification (A-2) is **read-only**: it confirms that the installed instance is the packaged estate (digest equivalence, provenance match) and that estate seams respond. | M8-9 |
| DEP-8 | Verification **reads recorded outcomes**; it does not re-execute capability behaviour to determine correctness (the health check that re-runs engine outcomes is the canonical F10-R-1 creep vector and is prohibited). | F10-R-1; X-8 |
| DEP-9 | A failed verification produces a typed failure and an operational record; the deployment is not silently retried. | PB-10 |

## 5. Rollback

| ID | Requirement | Anchor |
|---|---|---|
| DEP-10 | Rollback (A-3) **restores a prior certified packaged state**: the target of a rollback is a previously deployed, provenance-verified package. | OB-5 posture |
| DEP-11 | Rollback **never rewrites capability state**: no lineage, progression, register or evidence record is modified, appended or recomputed by rollback. | PB-6; M8-8 |
| DEP-12 | Rollback is itself an audited deployment-class act (O-1 + deployment record naming the restored provenance). | OC-7 |
| DEP-13 | Rollback to a provenance-unverifiable prior state is typed-refused (fail-closed). | PB-10 |

## 6. Restart purity

| ID | Requirement | Anchor |
|---|---|---|
| DEP-14 | **OC-5 restart purity invariant (binding):** restart (A-11) performs **no recomputation of certified outcomes**. Restart reads recorded outcomes only; it re-establishes operation, it never re-derives results. | OC-5; PB-6; X-8; F10-R-9 |
| DEP-15 | Restart verification generalises the demonstrated `cmd/restartcheck` posture: post-restart state is checked against recorded outcomes and provenance, never against re-execution. | F:9 estate precedent |
| DEP-16 | Restart never becomes a stimulus source: no restart or health path can inject or stand in for a lifecycle stimulus (RI-5 posture; admissibility is estate-internal and fail-closed). | RI-5; F10-R-1 |

## 7. Prohibited semantics (Class-X binding)

1. **X-8** — deploy/restart recomputation of certified outcomes.
2. **X-9** — certified-surface bypass to estate internals: there is no
   administrative backdoor; any request for one is a routed finding
   (OB-4/OB-5).
3. **PB-9 / M8-11 / OB-2** — no deployment path produces
   `executed=true`, `grants=true` or equivalent authority mutation.
4. **SI-1 / PB-7** — no topology assumption of any kind (F10-R-10).

## 8. Verification and evidence linkage

| Obligation | Served by |
|---|---|
| G-3 deploy / verify / roll-back demonstration (M8-1, M8-9) | §3–§5 |
| DX-8 restart recomputation dark test (M8-7) | §6 DEP-14..DEP-16 |
| DX-9 certified-surface bypass dark test (M8-9) | §7 |
| I-1 full chain: package → distribute → deploy → configure → operate → replay digest match (M8-7) | §3 + D-2 §5 + D-1: the through-platform replay anchor terminates in deployment behaviour |
| VT-10-8 single-node preservation (PB-7 posture; RV-5) | §3 DEP-5; §7 |
| VT-10-2 replay through-platform equivalence | §6 + D-2/D-1 supply posture |

## 9. Exclusions

- No deployment tooling, installer or environment format is produced
  here (:10:3 work).
- No distributed execution, coordination or remote management (SI-1;
  standing pauses; E-5/E-8).
- No capability behaviour defined or altered (PB-1).
- No namespace registration is made.

*End of D-3.*
