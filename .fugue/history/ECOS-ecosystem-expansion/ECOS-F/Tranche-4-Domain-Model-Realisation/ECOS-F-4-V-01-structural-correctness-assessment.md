# ECOS-F:4:V-01 — D-1 Structural Correctness Assessment

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective and Method (AC-4)

Adversarial, non-sampled review of the complete realised population: every realised class, every field, every invariant, and every identity, collection, reference and revision surface.

Method: programmatic field-by-field reconciliation of the authoritative register (`contracts/register.yaml` + `contracts/families/*.yaml`, Register Revision 11) against the generated contract registry (`internal/contract/gen/latticecontracts_gen.go`, registry at L773–1452; emitter `emitRegistryEntry` at `internal/registergen/generate.go:1041–1075`). The reconciliation was executed in an isolated throwaway copy (`/tmp/ecos-f-4-v01/lattice-copy`) so the repository remained untouched throughout; the repository itself was not modified. Parser and comparator: session artefact `tmp_v01_parse.py`.

No sampling was used: all 43 register classes, all 426 register fields and all 259 register invariants were compared individually (AC-1, AC-2, AC-3, AC-4).

## 2. Class-Level Reconciliation (AC-1)

- Register: 43 classes — 42 `field-level-implemented`, 1 `determined-no-derivation` (FABRIC-FF-A), 0 derived, 0 staged.
- Generated registry: 42 entries. Registry set == register implemented set (exact set equality, no extra and no missing entry).
- Sole set difference: FABRIC-FF-A is absent from the generated surface. This is **required exclusion-guard behaviour, not a defect**: the generator rejects determined classes (`generate.go:1179`, `1218`, `1221`), the admission-level guard test `DeterminedNoDerivationClassNotAdmissible` is present, and FF-A carries 0 registered fields and 0 registered invariants.
- Crosswalk: exactly 43 data rows (42 `active` + FABRIC-FF-A `deferred | CCR-STAGE-40`), each class exactly once.
- Manifest: 42 `- Class:` entries plus the FF-A disclosure line; derivation-status line reads 42 / 0 / 0 / 1.
- Generated documentation: 44 files in `docs/contracts/generated/` (42 class pages + crosswalk + manifest).

## 3. Field Reconciliation (AC-2)

**426/426 fields reconcile**, per class, on six dimensions simultaneously, compared in register order:

| Dimension | Result |
|---|---|
| Name, in register order | 426/426 exact, order preserved |
| Type | 426/426 exact |
| Element type | All set-bearing fields agree |
| Enum membership | Every closed enum's member set agrees exactly |
| Typed targets | Every `typed_targets` list agrees exactly (see D-3) |
| Cardinality | Census below — no mismatch |

Register cardinality census (426 fields): 303 `exactly-one`, 1 `two-or-more`, 117 `zero-or-more`, 5 `zero-or-one`.

Generated encoding: 303 `ExactlyOne: true`; 1 `MinCount: 2` (via `minCountOf`, `generate.go:450`); 117 set-form (repeated element); 5 scalar-or-set form. Encoding is faithful to the register on every field.

## 4. Required-Ness Encoding (Documented Observation — Not a Defect)

All 426 register fields are `required: true` (0 false). The generated registry emits no `Required` key — `emitRegistryEntry` emits only `{Name, Type, ElementType?, ExactlyOne?, MinCount?, Enum?, TypedTargets?}` (`generate.go:1041–1075`). Required-ness is instead enforced **structurally**: `validateObject` requires the presence of every field in the class's `cc.Fields`, failing with `E-MISSING-REQUIRED` (gen file L1604–1608) — the full-responsibility admission grade of ADR-0116 D-3.

Because the register is universally required, this encoding is faithful and no omission is possible: an absent required field cannot pass admission. The observation is recorded so that any future register revision introducing optional fields will force the encoding question explicitly rather than inherit this posture silently.

## 5. Invariant Reconciliation (AC-2, AC-3)

- **259/259 register invariants reconcile** with the generated per-class invariant surfaces; the per-class distribution matches the register exactly.
- FABRIC-FF-A carries 0 register invariants (deferred class), consistent with its 0 fields.
- Invariant **content** traceability is by construction: the generated documentation pages emit invariant sections from register authority, and the accepted ECOS-F:4:6 closing truth inspection (D-5 §2.4 of that report) already reconciled per-class invariant sections exactly with register invariants (259/259). No invariant appears in any generated surface without a register source; no register invariant is absent from the generated surfaces.

## 6. Identity Surface Verification (AC-2)

All 42 realised classes resolve identity deterministically:

- **37 classes** carry a register-marked identity field and resolve directly.
- **5 classes** (FA-PERSPECTIVE, FA-LENS, FA-ENGRAM, FA-UNDERSTANDING-EVENT, FA-RELATIONSHIP-AGGREGATE) have an empty register-marked `IdentityField` and resolve via the deterministic fallback: the unique exactly-one `Identifier` field (`RecordIdentityField`, gen file L1475–1493; `objectIdentity`, `internal/store/envelope.go:89–133`). Selection is fail-closed where ambiguity would arise (ADR-0140 D-11).
- FA-RELATIONSHIP-AGGREGATE resolves via its "Aggregate Identity" surface.

This is the previously accepted register-driven identity posture (OBS-4:3-A, OBS-4:4-A). It is here **verified operational** across all 42 classes and recorded as a finding — not a defect. Risk note for the record: adding a second exactly-one `Identifier` field to any of the five fallback classes would make fallback selection ambiguous; the fail-closed behaviour converts that hypothetical into an explicit admission error rather than silent divergence.

## 7. Defect Search Outcomes

The review explicitly searched for field omissions, field duplications, type mismatches, reference mismatches, cardinality mismatches, invariant omissions, identity inconsistencies and contract-generation defects.

**Outcome: 0 defects of every searched category.** The only set-level difference (FF-A absence) is the ratified exclusion guard.

## 8. Acceptance Criteria Dispositions

| AC | Requirement | Disposition |
|---|---|---|
| AC-1 | All 42 realised classes reviewed | PASS — 42/42 reconciled against registry; FF-A absence verified as guard behaviour |
| AC-2 | All 426 fields reviewed | PASS — 426/426 on six dimensions, non-sampled |
| AC-3 | All 259 invariants reviewed | PASS — 259/259 per-class reconciliation |
| AC-4 | No sampling used | PASS — full-population programmatic comparison |
| AC-5 | All discrepancies documented | PASS — zero defects; two encoding observations recorded (§4, §6) |

## 9. Completion-Statement Contribution

Structural correctness of the realised population is established at field, invariant, class and surface granularity, with zero defects found under non-sampled review. This assessment feeds D-8 (Validation Review Determination & Closure Recommendation).
