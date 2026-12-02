# F14 Entry Estate

> ECOS-F:14 — Lattice 1.0 Implementation Realisation. Entry-gate
> disposition, deferred-concern catalogue pointers and the implementation
> backlog required by EG-14-D (commission act §7). Status: filed at
> tranche opening, 2026-12-02. The backlog is a planning baseline —
> workstream commencement requires the EG-14-E/F/G charter approvals
> (and the F14-ARCH-1 disposition for S-4/S-5).

## 1. Entry-Gate Disposition (commission act §7)

| Gate | State | Evidence |
|---|---|---|
| EG-14-A — F:13 certification disposition preserved | MET | `AUTHORITY-ECOS-F-13-CERTIFICATION-DISPOSITION-01.md` filed and committed (chorais `02fac87d`) |
| EG-14-B — F:13 repository baselines committed and clean | MET | Chorais `main` `02fac87d` clean (excluded scratch untracked per standing exclusions); Lattice `main` `605e6fe` clean |
| EG-14-C — Deferred concern estate catalogued | MET | §2 below + source records (F:12 D-1..D-5; F:13:1 reconciliation; EG-13-B OC register) |
| EG-14-D — Implementation backlog established | MET | §3 below (this artefact) |
| EG-14-E — Registry implementation charter approved | PENDING-DECISION | `F14-CHARTER-REGISTRY.md` DRAFT — Authority approval required; S-1/WS-14-A commencement blocked |
| EG-14-F — Topology implementation charter approved | PENDING-DECISION | `F14-CHARTER-TOPOLOGY.md` DRAFT — Authority approval required; S-2/S-3/WS-14-B commencement blocked |
| EG-14-G — CLI implementation charter approved | PENDING-DECISION | `F14-CHARTER-CLI.md` DRAFT — Authority approval required; S-7/§4 CLI/WS-14-C commencement blocked |
| EG-14-H — Success metrics approved | MET | Commission §8 SM-1..SM-10 approved verbatim |

## 2. Deferred-Concern Catalogue (EG-14-C)

Sources: `ECOS-F-12-8-d3-deferred-concern-disposition.md` (D-1..D-5),
`ECOS-F-13-1-d5-deferred-concern-reconciliation.md`,
`EG-13-B-CONCERN-TRACKING.md` (OC-1..OC-6).

| Item | Current posture | F:14 disposition |
|---|---|---|
| D-1 (Required Before F:13) | EMPTY — confirmed at :13:1 | N/A — no entry blocker |
| D-2 — C-12 fidelity contract | CLOSED at F:13:2 (FID-1..FID-6; `lattice/internal/fidelity`; `fidelitycheck`) | Preserved; realised surfaces must hold the fidelity contract |
| D-2 — F12-RFC-REG-01 realisation residuals | Preserved-conditional (certified-if-realised) | Realisation within authorised scope serves these residuals; activation of the *cross-registry/cross-estate* residuals remains D-3-gated |
| D-3 — Registry Federation / Family / Cross-Registry Discovery / Cross-Estate Interoperability realisation | Future Programme — NOT activated (OC-5; GAP-10/GAP-11) | Requires separate Authority decision; **intersects F14-ARCH-1** — S-1 family machinery within the single estate vs cross-estate operation is exactly the routed question |
| D-3 — F12-C Realisation | Future Programme (non-foundational posture; LD-3.2) | NOT activated |
| D-3 — DF-C successors; selected F10-OQ items | Future Programme | NOT activated |
| D-4 (Discarded) | CONFIRMED | N/A |
| D-5 (Governance Owned) | Routes recorded, untouched (TR-10 → GOV; OC-4) | NOT activated |
| OC-1 | CLOSED (CC-1 ratification) | N/A |
| OC-2 — certification continuation HR-2/HR-6/HR-7/HR-8 | Tracked (CC-2) | Carried; discharge opportunities recognised in DECOR §Opportunities |
| OC-3 — GAP-9 machine-checkable logs | Tracked (CP-F evidentiary completeness) | F:14 gate logs collected under `tests/results/` from the start |
| OC-4 — TR-10 governance residual | Governance-owned (GOV) | NOT activated |
| OC-5 — D-3 candidates | Preserved | NOT activated; F14-ARCH-1 is the live intersection |
| OC-6 — EG-13-B/D/G tracking | Tracked until closure or routing (CC-3) | Carried into F:14→CP-F continuity |

## 3. Implementation Backlog (EG-14-D)

Backlog identifiers BL-<stream>-<n>. Every item carries its F:12/F:13
anchor (the conformance reference) and its commission scope tag. No item
commences until its stream gate passes.

### BL-R — Registry Realisation (S-1; O-2; gate EG-14-E; anchor ADR-0147)

| ID | Item | Anchor |
|---|---|---|
| BL-R-1 | Registry core operations: create / update / remove / enumerate / search / query / validate / reconcile / export / audit | ADR-0147 REG-1..REG-18; S-1 Registry Operations |
| BL-R-2 | Authority registry | ADR-0145 DT-1/DT-2; ADR-0147 |
| BL-R-3 | Topology registry | ADR-0145; ADR-0147 |
| BL-R-4 | Capability registry | ADR-0147 REG-17 (scheme enumeration); HR-6/GAP-6 discharge opportunity |
| BL-R-5 | Identity registry | ADR-0146 AM-1..AM-8 |
| BL-R-6 | Routing registry | ADR-0146 DM-1..DM-10 |
| BL-R-7 | Federation registry | ADR-0148; **F14-ARCH-1-gated for cross-estate semantics**; single-estate registry surface NOT gated |
| BL-R-8 | Collaboration registry | ADR-0148; **F14-ARCH-1-gated for cross-boundary semantics** |
| BL-R-9 | Registry relationships: lineage, ownership, authority association, hierarchy, inheritance, federation membership, route participation | ADR-0147 REG-6..REG-8; S-1 Registry Relationships |
| BL-R-10 | Registry conformance: mapping to REG-1..REG-18 + F12-RFC-REG-01 dispositions; golden/dark/integration evidence | T-13-2 discipline; ADR-0147 |

### BL-A — Addressing Realisation (S-2; O-4; gate EG-14-F; anchor ADR-0146)

| ID | Item | Anchor |
|---|---|---|
| BL-A-1 | Lattice addressing: identity, location, resolution, routing, lookup, verification | ADR-0146 four-layer model; AC-CONV-02-1..3 |
| BL-A-2 | Node addressing + node-test (single-authority-domain demonstration) | ADR-0145 N-1..N-5; HR-2/GAP-2 discharge opportunity |
| BL-A-3 | Sub-lattice addressing | ADR-0145 sub-lattice posture |
| BL-A-4 | Route addressing | ADR-0146 DM chain |
| BL-A-5 | Federation addressing | ADR-0148; **F14-ARCH-1-gated** |
| BL-A-6 | Authority-domain addressing | ADR-0145/ADR-0146 |
| BL-A-7 | Boundary addressing | ADR-0145 |
| BL-A-8 | Addressability ≠ Authority preserved in implementation (no elevation) | AC-CONV-02-3/AC-CONV-02-5 |

### BL-T — Topology Realisation (S-3; O-3; gate EG-14-F; anchor ADR-0145)

| ID | Item | Anchor |
|---|---|---|
| BL-T-1 | Lattice instances + lattice families | ADR-0145 DT-1/DT-2; S-3 |
| BL-T-2 | Sub-lattice structures | ADR-0145 |
| BL-T-3 | Topology boundaries, containment, separation | ADR-0145 AC-CONV-01-4/5 |
| BL-T-4 | Topology discovery + verification | ADR-0145 Node Test; ADR-0146 discovery chain |
| BL-T-5 | Governance → Visibility → Discovery → Addressing/Resolution chain realised end-to-end | ADR-0146 DM-1..DM-10, VG-1..VG-5; :13:2 DCV evidence as baseline |

### BL-M — Mesh Realisation (S-4; O-6; gate EG-14-F charter **and F14-ARCH-1**; anchor ADR-0149)

| ID | Item | Anchor |
|---|---|---|
| BL-M-1 | Mesh topology + verification within the single-estate fabric plane | ADR-0149; GAP-14 posture |
| BL-M-2 | Mesh discovery / routing / visibility machinery | ADR-0149 MD-1..MD-5, MA-1..MA-4 — **F14-ARCH-1-gated** |
| BL-M-3 | Mesh collaboration / federation surfaces | ADR-0149 seam doctrine — **F14-ARCH-1-gated** |

### BL-F — Federation Realisation (S-5; O-5; gate EG-14-F charter **and F14-ARCH-1**; anchor ADR-0148)

| ID | Item | Anchor |
|---|---|---|
| BL-F-1 | Federation contracts / participation / boundaries machinery | ADR-0148 FD-1..FD-4, FP-1..FP-5 — **F14-ARCH-1-gated** |
| BL-F-2 | Federation routing + authority controls | ADR-0148 FT-1..FT-4 — **F14-ARCH-1-gated** |
| BL-F-3 | Federation verification; structural-absence evidence honestly extended (SP-4) | :13:2 AV-series; FL-11-1 |

### BL-C — Collaboration Realisation (S-6; gate EG-14-F charter **and F14-ARCH-1**; anchor ADR-0148)

| ID | Item | Anchor |
|---|---|---|
| BL-C-1 | Collaboration channels / governance / routing / visibility / verification machinery | ADR-0148 CB-1..CB-7, AB-1..AB-5, XE-1..XE-5 — **F14-ARCH-1-gated** |

### BL-X — CLI + Human Testing (S-7; O-7/O-8; gate EG-14-G; anchors ADR-0150, §4/§5)

| ID | Item | Anchor |
|---|---|---|
| BL-X-1 | `lattice registry` command family (list/show/create/update/delete/query/search/validate/audit/export) | act §4 |
| BL-X-2 | `lattice address` family (list/resolve/verify/show/trace) | act §4 |
| BL-X-3 | `lattice topology` family (list/show/validate/graph/verify) | act §4 |
| BL-X-4 | `lattice node` family (create/remove/list/show/verify/address) | act §4 |
| BL-X-5 | `lattice federation` family (list/show/create/validate/verify) | act §4 — **F14-ARCH-1-gated for cross-estate semantics** |
| BL-X-6 | Discovery commands (discover/query/lookup/trace) | act §4 |
| BL-X-7 | Verification commands (verify/validate/audit/diagnostics) | act §4; reuses `absencecheck`/`fidelitycheck` instruments |
| BL-X-8 | Operator review commands (doctor/inspect/status/explain) | act §4 |
| BL-X-9 | Usability walkthroughs U-1..U-8 + operator feedback + findings report | act §5 |

### BL-V — Verification Estate + Release Candidate (O-9; SM-10; EC-14-J/L; ungated assembly items over approved streams)

| ID | Item | Anchor |
|---|---|---|
| BL-V-1 | Capability → convergence-ADR coverage map (F14-D9 support; HR-7/GAP-7 discharge opportunity) | ADR-0145..0150; EG-13-D lineage |
| BL-V-2 | Verification suite green: regen gate, corpus, vet/build/gofmt, absencecheck, fidelitycheck | T-13-2 discipline; EC-14-J |
| BL-V-3 | Lattice 1.0 release-candidate package (F14-D9) — ADR-0150-conformant or divergence routed | ADR-0150; F14-ARCH-1 disposition shapes the exclusion posture recorded in the package |
| BL-V-4 | Tranche closure recommendation (F14-D10) | EC-14-A..M |

## 4. Sequencing Note

Dependency order (architectural, not numerical — AD-NR-3 lineage):
registry core (BL-R-1) → addressing (BL-A-1) → topology (BL-T-1..4) →
CLI families over operational subsystems (BL-X-*) → verification estate
(BL-V-*) → release candidate. Mesh/federation/collaboration items are
gated on F14-ARCH-1 and sit at the seam per ADR-0149. The single-estate
surfaces (BL-R-1..6/9/10, BL-A-1..4/6..8, BL-T-*, BL-M-1, BL-X-1..4/6..9,
BL-V-*) are commission-authorised subject only to their charter gates.
