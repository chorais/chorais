# F14 Charter — CLI Realisation and Human Testing

Status: **DRAFT**
Authority: **NOT APPROVED** (charters never approve themselves)
Tranche: ECOS-F:14 — Lattice 1.0 Implementation Realisation
Entry gate: **EG-14-G** (CLI implementation charter approved)
Workstream: WS-14-C / backlog BL-X-1..BL-X-9
Commission: AUTHORITY-ECOS-F-14-OPENING-COMMISSION-01 (§3 S-7; §4 CLI
Realisation Requirement; §5 Usability Review Requirement; §2 O-7/O-8)

## 1. Purpose

Deliver the complete operator-facing CLI estate and the structured
usability programme, so that **a human can install, inspect, create,
query, verify and operate a lattice without requiring internal
implementation knowledge** (act §3 S-7).

## 2. Deliverables

- CLI command families per commission §4 (minimum surface; the final
  surface may exceed but not provide less):
  - `lattice registry` — list, show, create, update, delete, query,
    search, validate, audit, export (BL-X-1)
  - `lattice address` — list, resolve, verify, show, trace (BL-X-2)
  - `lattice topology` — list, show, validate, graph, verify (BL-X-3)
  - `lattice node` — create, remove, list, show, verify, address (BL-X-4)
  - `lattice federation` — list, show, create, validate, verify (BL-X-5;
    **F14-ARCH-1-gated for cross-estate semantics**)
  - discovery — `lattice discover`, `lattice query`, `lattice lookup`,
    `lattice trace` (BL-X-6)
  - verification — `lattice verify`, `lattice validate`, `lattice audit`,
    `lattice diagnostics` (BL-X-7; reuses the `absencecheck` and
    `fidelitycheck` instruments from F:13:2)
  - operator review — `lattice doctor`, `lattice inspect`, `lattice
    status`, `lattice explain` (BL-X-8)
- Usability walkthroughs U-1..U-8: installation; first-use; registry
  management; discovery; federation; topology; operator feedback
  review; usability findings report (BL-X-9).
- Tranche deliverable contributions: **F14-D6 CLI Realisation**, **F14-D7
  Human Usability Review**; supports SM-8/SM-9.

## 3. Conformance Frame

- CLI commands surface operational subsystems built under the
  EG-14-E/EG-14-F charters — the CLI is a **presentation and operator
  layer over realised capability**, not a substitute for it (act §6:
  no documentation-for-implementation substitution).
- ADR-0150 Lattice 1.0 Definition governs the operator-visible surface
  semantics (single estate; single node; authority-bounded), subject to
  the F14-ARCH-1 disposition for federation/mesh command semantics.
- Fail-closed posture (ISR lineage): every command refuses cleanly
  outside its authority; dark tests demonstrate refusal and boundary
  preservation.

## 4. Constraints

- No ADR-0145..0150 modification; no architecture determination; no
  D-3 activation; no standing-pause lift.
- Every command carries golden-path and fail-closed (dark) verification;
  seam-crossing commands carry integration evidence; regeneration gate
  PASS.
- No Store-semantics change without the RC-11-1..RC-11-3 restart chain.

## 5. Approval

Approval of this charter by the Programme Authority discharges
**EG-14-G** and authorises commencement of WS-14-C (BL-X-1..BL-X-4,
BL-X-6..BL-X-9). BL-X-5 (federation command family) cross-estate
semantics additionally require the F14-ARCH-1 disposition.
