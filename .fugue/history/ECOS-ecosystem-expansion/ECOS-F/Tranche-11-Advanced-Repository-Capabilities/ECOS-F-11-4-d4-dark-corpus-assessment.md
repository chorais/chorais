# ECOS-F:11:4 — D-4: Dark Corpus Assessment

> Work unit: ECOS-F:11:4 — Repository Capability Verification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11.
> Executed 2026-12-01 against lattice `56e0536`, tree clean,
> Register Revision 14.

## 1. Scope

Assessment of the EV-11-X dark evidence estate: the generated
repository dark corpus (`tests/fixtures/repository/rep-dark-*.yaml`,
17 scenarios, Register-14-pinned manifest) plus the dark-path tests of
the repository layer, executed uncached across filesystem, sqlite and
postgres (live).

## 2. Corpus Determination

| Measure | Result |
|---|---|
| Dark scenarios exercised | 17/17 |
| Execution coverage | 3 providers × 17 scenarios (+ parent) = 68/68 PASS |
| Fail-closed outcomes | 17/17 refused, none silent, none partial |
| ET-typing expectations | 17/17 asserted against declared `Expect` (ET class + F11-* rule identity) |
| Provider uniformity | 17/17 identical refusal behaviour across all providers |
| Atomicity (INV-11-5) | Estate digest before/after every refusal attempt asserted unchanged — every scenario, every provider |

**Determination: 17/17 FAIL-CLOSED · PASS.**

## 3. Scenario Inventory and Typing

| Scenario | Prohibited behaviour | Expected posture |
|---|---|---|
| rep-dark-update-unbound | Update without bindable predecessor (incl. FA-LENS surface) | Refused — F11-UPS-BINDING (ET-2) |
| rep-dark-update-competing | Competing successors for one identity | Refused — F11-UPS-COMPETING |
| rep-dark-update-absent-predecessor | `Supersedes` targeting a non-existent record | Refused — F11-UPS-BINDING |
| rep-dark-update-terminal | Update beneath a terminal tombstone | Refused — F11-DEL-TERMINAL lineage |
| rep-dark-update-carrier | Update record carrying a retirement marker | Refused — F11-DEL-CARRIER (AD-11-3-R2 convention) |
| rep-dark-persist-carrier | Admission carrying a retirement marker | Refused — F11-DEL-CARRIER |
| rep-dark-retire-unmarked | Retirement without mandatory tombstone marker | Refused — F11-DEL-BINDING |
| rep-dark-retire-malformed | Malformed tombstone document | Refused — ET-1 typed |
| rep-dark-retire-absent-target | Retirement of a non-existent identity | Refused — typed refusal |
| rep-dark-retire-terminal-identity | Second retirement of an already-terminal identity | Refused — F11-DEL-TERMINAL |
| rep-dark-registry-stale-revision | Admission at non-current register revision under Registry Mode | Refused — F11-RM-REVISION |
| rep-dark-registry-unknown-class | Admission of an unregistered class under Registry Mode | Refused — F11-RM-CLASS |
| rep-dark-lens-update | Lens-surface update attempt (no `Supersedes` field) | Refused — F11-UPS-BINDING (UPS-9 posture) |
| rep-dark-page-size-zero | Zero page size | Refused — F11-PAG-SIZE |
| rep-dark-page-size-over-bound | Page size over declared bound | Refused — F11-PAG-SIZE |
| rep-dark-page-cursor-malformed | Malformed cursor | Refused — F11-PAG-CURSOR |
| rep-dark-index-divergence | Index inconsistent with store truth | Fail-closed — F11-IDX-DIVERGENCE (IDX-2) |

Document-level dark fixtures (`rep-doc-*` negative cases: stale
revision, unknown class, tomb-malformed, tomb-unmarked, carrier) are
exercised through the same corpus runner and assertion machinery.

## 4. Coverage Against the AR Matrix

The corpus estate exercises the refused side of the AR-1..AR-14
behaviour-disposition matrix (D-4 §5 of the ratified specification
estate, adopted at AD-11-2-R6) as realised and reviewed at
AUTHORITY-ECOS-F-11-3-REVIEW-01. No additional refused behaviour was
identified during verification that is not covered by the corpus (see
VF-V-2). Read-path conflict detection (F11-UPS-CONFLICT,
F11-DEL-CONFLICT) additionally defends invariants against raw
out-of-band writes beneath the layer, verified by
`TestReadPathConflictDetection`.

## 5. Boundary Observations

- **VT-11-10 (cornerstone preservation)**: the dark corpus confirms no
  certified-surface bypass and no governance-equivalent record
  creation — every prohibited attempt terminates in a typed refusal at
  the layer boundary; nothing executes outside certified Store
  surfaces.
- **F11-UPS-CLASS**: defence-in-depth check retained per AD-11-3-R5
  ("unreachable does not imply unnecessary"); the corpus runner's
  cross-class protection operates as invariant insurance.
- **Non-assessment (VT-11-8)**: no operational records exist to be
  mis-consumed as assessment input (structural absence — VF-V-1).

## 6. Determination

The dark corpus is complete (VO-11-2), fail-closed, correctly typed and
provider-uniform. EV-11-X is verified at verification grade.

**M-11 impact: none recorded** — milestone determination remains
future Authority work after verification, certification and
independent validation (SD-11-4-2; Implemented ≠ Validated).
