# ECOS-F:9:5 — D-9: CR-9-1 Correction (Family YAML Note Alignment)

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01,
> deliverable D-9: "Perform the authorised correction recorded under
> CR-9-1 by aligning the family YAML note with the governing
> specification estate. The correction shall be administrative
> only." Executor: Fugue agent · 2026-11-27. CORRECTION RECORD —
> administrative; no doctrinal interpretation altered.

## 1. Authority basis

AUTHORITY-ECOS-F-9-4-REVIEW-01 §4 **CR-9-1 (Accepted Observation)**:

- The family YAML note and the governing specification estate use
  different descriptions of the RI-4/RI-5 input-class posture.
- The Authority determined: *the governing specification estate is
  authoritative*; the YAML note "shall be corrected during the next
  applicable maintenance opportunity"; no doctrine change implied.

ECOS-F:9:5 is that next applicable maintenance opportunity (the
family contract is being touched in-14 for the ECOS-LIFECYCLE 46th
class admission and typed_targets extension), and this commission
expressly authorises the correction as D-9.

## 2. Correction performed

File: `contracts/families/f-ecos-reeval.yaml` (the F-ECOS-R family
contract). The family-YAML note describing the closed typed target
set was aligned to the governing specification estate: RI-4 lifecycle
events are representable (completed in this work unit via
`ClassLifecycleRef`/`classifyInput`); RI-5 stimulus events remain
unrepresentable and fail closed through typed refusal. The note now
matches the language of the governing :9:2/:9:3 specification estate
as adopted and as realised.

Constraint honoured: the registergen YAML rule that plain-scalar
values containing `": "` fail was respected — the file continues to
pass the registergen verification gate.

## 3. Scope of the correction

- **Administrative only** — a documentation note inside the family
  contract. No typed-target set change beyond the D-2/D-5-adjacent
  RI-4 completion already CR-9-classified (ΔR-5); no semantic change
  to any class, family, invariant or floor.
- The **governing specification estate** (REQ-9 / RI / A / RO / LC /
  NSR estates) was not modified — it remains authoritative, as the
  Authority determined.
- No doctrine, ADR, D-CON, certification-floor or Registry
  Architecture file was touched by this correction.

## 4. Verification

- `go run ./cmd/registergen -verify` → **REGENERATION GATE: PASS
  (empty diff)** — the corrected file is exactly what the generator
  produces from the register; Register stays **Revision 14,
  additive in-14**.
- `go build ./...` PASS; `go vet ./...` PASS; all package tests pass
  (lifecycle 17/17; reeval 14/14).

## 5. Status

CR-9-1 is **executed and closed at the correction level**: the
divergence flagged at :9:4 review no longer exists in the repository.
The authoritative description and the family YAML note now agree.

*End of D-9.*
