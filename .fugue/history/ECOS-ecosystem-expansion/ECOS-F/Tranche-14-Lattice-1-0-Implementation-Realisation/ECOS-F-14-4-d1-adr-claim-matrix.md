# ECOS-F-14-4-d1 — ADR Claim Matrix (F14-D4-D1)

> Work unit: **ECOS-F:14:4** — Lattice 1.0 Integration, Understanding and Capability Validation.
> Commission: **AUTHORITY-ECOS-F-14-4-COMMISSION-01**. Deliverable F14-D4-D1.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: full-corpus reconciliation of ADR-0145..ADR-0150 against the realised Lattice estate
> (lattice HEAD `4cc637f`), cross-checked against executable scenario evidence
> (ECOS-F-14-4-scenarios.log, ECOS-F-14-4-corroborating-gates.log).

## 1. Scope and method

Every major architectural claim in the six governing ADRs was mapped to
realised evidence in the Lattice repository. Status values:

IMPLEMENTED · PARTIALLY IMPLEMENTED · SIMULATED · MISSING · DRIFTED · SUPERSEDED
· N/A-DEF (declared-deferred by accepted authority action and therefore not a
claim against this tranche).

Claim inventory: **152 claims** across ADR-0145 (identity/authority), ADR-0146
(discovery/visibility chain DM-1..DM-10, VG-1..VG-5), ADR-0147 (registry
REG-1..), ADR-0148 (lifecycle), ADR-0149 (mesh MA-*, MD-*), ADR-0150
(single-estate boundary posture).

## 2. Status totals

| Status | Count |
|---|---|
| IMPLEMENTED | 78 |
| PARTIALLY IMPLEMENTED | 22 |
| MISSING | 2 |
| DRIFTED | 0 |
| SUPERSEDED | 3 |
| N/A-DEF (authorised deferral) | 47 |

Zero DRIFTED claims: no realised behaviour contradicts an ADR statement.
Two MISSING claims are mesh-operational claims authorised-but-unrealised under
F14-ARCH-1 Option B (below). Twelve claims remain EXEC-flagged pending
scenario execution; the WS-14-D scenario evidence (SM-14-D-1..7) resolves the
material ones as recorded in §4.

## 3. MISSING claims — mesh operational machinery

- **ADR-0149 MD-1 / MA-3 — operational mesh machinery.** No mesh routing,
  mesh discovery or mesh collaboration implementation exists. Realised
  posture: the **MESH RESERVATION GATE** (`internal/behaviour/visibility.go`,
  VIS-CLASS-MESH — "Mesh classification is reserved and inactive (ADR-0136
  D-5; CAND-0135-NQ2)") plus the machine-verified structural absence gate
  (`internal/absence/absence.go`; AB-1..AB-7 all PASS, stems
  `federat collaborat crossestate crossboundary`, 46 register classes / 216 Go
  files scanned). Scenario corroboration: SM-14-D-7 admits a Mesh-classified
  assertion and the access gate denies it fail-closed (VISIBILITY-DENIED) —
  the reservation is operational; the machinery it reserves is not.
- **Disposition.** Authorised absence under F14-ARCH-1 Option B and
  ADR-0150 (no cross-estate federation/interoperability/collaboration; D-3
  unactivated). Recorded as MISSING WITH AUTHORISED DISPOSITION, not
  conformance drift. `internal/fabric` is an ALPHA-DEMO DOT visualisation
  (ALPHA-DEMO:2), not mesh infrastructure.

## 4. EXEC-flagged claims resolved by WS-14-D scenarios

| EXEC claim | Scenario verdict | Evidence |
|---|---|---|
| Registry/admission/lifecycle operational | CONFIRMED IMPLEMENTED | D-1 create/show/resolve/discover/verify all exit 0; dark absent-identity ET-2 exit 1 |
| DM-1 chain end-to-end executable | CONFIRMED IMPLEMENTED | D-2/D-6: full 6-stage chain, monotonic narrowing, discovery record persisted, ordering digest deterministic |
| Perspective influences discovery | **NOT REALISED** | D-2: identical ordering digest `81e3efba…` before/after perspective creation |
| Lens mediates discovery | **NOT REALISED** | D-3: no `-lens` flag on the discover operator; identical digest `81e3efba…` with and without lens present |
| Engrams operational | **PARTIAL** | D-4: created/addressed/traced/verified; content VISIBILITY-DENIED on the VG-2 fail-closed plane; discovery counts denial content-free |
| Understanding→engram production | **NOT REALISED** | D-4: UE link is placeholder `fa-understanding-event-000` (`internal/operator/craft.go` L296-300); understanding provider is the echo demonstrator (`cmd/understanding/main.go`) |
| Knowledge evolution | PARTIAL | D-5: assertion successor chain UPS-2 operational (tip `d5-claim-2`); perspective/lens/engram update refused UPS-9 |
| Authority differential visibility | PARTIAL (classification-driven) | D-7: Standard delivers; Mesh denies; denial counted content-free; **no role model** (PSU-004) |
| Chorais integration | PARTIAL | D-6: CLI operator surface is the only realised integration boundary; no programmatic client or service surface (no net/http) |
| Discovery scope breadth | PARTIAL | D-3: FA-PERSPECTIVE/FA-LENS scopes are outside the ratified discovery scope set (ECOS-F:6 content-free denial) and additionally B-7 denied |

## 5. Secondary gaps (recorded, not blocking)

- **G-2** — collaboration/federation crossing machinery absent in Option-B
  scope (consistent with ADR-0150; absence machine-verified).
- **G-3** — no first-class "Everything" discovery scope (DM-6); the default
  ratified scope set is FA-ASSERTION, FA-COLLECTION, FA-ENGRAM,
  FA-RELATIONSHIP (evidenced in every discover transcript).
- **G-4** — weak-reference verification-state attribute unrealised (VG-3).
- **G-5** — admission-governance depth unverified beyond the certified
  conformance estate.
- **G-6** — discovery chain stage-1 composition assessed ADDITIVE (not drift).
- **Corrections applied during reconciliation** (recorded for audit): the
  registry seam is `internal/registryseam` (not `internal/seam`); exactly 45
  declared register classes at Register Revision 14 (topology class-coverage
  check confirms "45 declared classes covered across 6 owning boundaries").

## 6. Bottom line

The realised estate implements the governing ADR baseline without a single
drifted claim. The two MISSING claims are the authority-dispositioned mesh
machinery. The material unrealised surface is not architectural divergence —
it is the understanding/interpretive layer (perspective influence, lens
execution, engram production) and estate-wide identity/attribution, routed in
the walk-the-walk report (F14-D4-D10).
