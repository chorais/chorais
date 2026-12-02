# F14 Charter — Topology and Addressing Realisation

Status: **DRAFT**
Authority: **NOT APPROVED** (charters never approve themselves)
Tranche: ECOS-F:14 — Lattice 1.0 Implementation Realisation
Entry gate: **EG-14-F** (Topology implementation charter approved)
Workstreams: WS-14-B (BL-A-1..BL-A-8, BL-T-1..BL-T-5); gated-adjacent
WS-14-D (mesh) / WS-14-E (collaboration) / WS-14-F (federation) share
this charter gate but additionally require the F14-ARCH-1 disposition
Commission: AUTHORITY-ECOS-F-14-OPENING-COMMISSION-01 (§3 S-2/S-3/S-4/
S-5/S-6; §2 O-3/O-4/O-5/O-6)

## 1. Purpose

Deliver operational topology and addressing implementations conformant
with **ADR-0145 Authority-Boundary Topology** (AD-CONV-4) and
**ADR-0146 Addressability and Discovery Architecture** (AD-CONV-5):
lattice instances and families, sub-lattice structures, topology
boundaries, the four-layer addressability model and the realised
Governance → Visibility → Discovery → Addressing/Resolution chain.

## 2. Deliverables

- Lattice instances + lattice families; sub-lattice structures
  (BL-T-1/BL-T-2).
- Topology boundaries, containment, separation; topology discovery and
  verification (BL-T-3/BL-T-4).
- End-to-end discovery chain realisation over the DM-1..DM-10 /
  VG-1..VG-5 doctrine (BL-T-5).
- Addressing: lattice, node, sub-lattice, route, authority-domain and
  boundary addressing with identity, location, resolution, routing,
  lookup, verification (BL-A-1..BL-A-4, BL-A-6..BL-A-7).
- Node-test and single-authority-domain demonstration (BL-A-2) —
  discharges the HR-2/GAP-2 certification-continuation opportunity.
- Addressability ≠ Authority preserved in implementation — no elevation
  (BL-A-8; AC-CONV-02-3/AC-CONV-02-5).
- Tranche deliverable contributions: **F14-D2 Addressing Realisation**,
  **F14-D3 Topology Realisation**; supports SM-4/SM-5.

## 3. Conformance Frame

- ADR-0145 (topology; Node Test; authority-boundary posture), ADR-0146
  (addressability model; discovery chain; DM-9 access alignment
  preserved per the :13:2 ACA evidence).
- F:13 baseline: the discovery estate was verified against post-F:12
  doctrine at :13:2 (DCV-1..DCV-7) with honest negatives; realisation
  extends, never contradicts, that evidence.
- Mesh (BL-M-*), federation (BL-F-*) and collaboration (BL-C-*) items
  listed in `F14-ENTRY-ESTATE.md` under this charter's stream family are
  **F14-ARCH-1-gated**: their single-estate fabric-plane portions are
  commission-authorised, but cross-estate/cross-boundary semantics
  require the F14-ARCH-1 disposition.

## 4. Constraints

- No ADR-0145..0150 modification; no architecture determination; no
  D-3 activation; no standing-pause lift; no Store-semantics change
  without the RC-11-1..RC-11-3 restart chain.
- SP-4/FL-11-1: structural-absence evidence preserved or honestly
  extended by any realised surface.
- T-13-2 discipline: golden + dark + integration evidence; regeneration
  gate PASS.

## 5. Approval

Approval of this charter by the Programme Authority discharges
**EG-14-F** and authorises commencement of WS-14-B (BL-A-*, BL-T-*).
WS-14-D/WS-14-E/WS-14-F commencement additionally requires the F14-ARCH-1
disposition (recorded separately).
