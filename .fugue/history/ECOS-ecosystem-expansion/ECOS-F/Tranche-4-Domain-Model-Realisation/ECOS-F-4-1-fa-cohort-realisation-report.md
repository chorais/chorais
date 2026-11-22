# ECOS-F:4:1 — D-1 FA Cohort Realisation Report

## Status

Submitted for Authority Acceptance Review.

## 1. Commission

ECOS-F:4:1 FA Cohort Realisation was commissioned under ECOS-F:4 Domain Model Realisation (OPEN), following acceptance and closure of ECOS-F:4:0 Pipeline Extension & Regeneration Hardening.

The work unit's purpose: realise the seven remaining FA cohort classes as executable, traceable, certified and regenerable software artefacts using the hardened generation pipeline, proving the end-to-end realisation path for the first family within the Register Revision 6 population.

## 2. Executive Summary

The FA cohort realisation is execution-complete. All seven commissioned classes are realised as generated Go types with validator surfaces, fixtures, tests, crosswalk entries, manifest entries and class documentation pages. The register advanced from Revision 6 to Revision 7 and the full gate battery passed:

| Gate | Result |
|------|--------|
| Build | PASS |
| Vet | PASS |
| Tests (all packages) | PASS |
| Regeneration verification (empty diff) | PASS |
| Determinism double-run (byte-identical) | PASS |
| Certification (full battery) | PASS |
| SD-1 restart validation — filesystem provider (two-phase, separate processes) | PASS |
| SD-1 restart validation — sqlite provider (two-phase, separate processes) | PASS |

No register derivation content was mutated. No non-FA class was realised. No standing pause was lifted. FA-ASSERTION generated surfaces remain byte-identical to the certified Revision 6 baseline apart from the revision line advance (6 → 7).

## 3. Register Amendment

- `contracts/register.yaml`: revision advanced `6 → 7`; `supported_revisions: [1..7]`; revision envelope widened with compatibility retained for persisted revision 1–6 records (certified restart behaviour preserved).
- `contracts/families/fa-knowledge.yaml`: seven classes promoted from `field-level-derived` / `deferred` to `field-level-implemented` / `active`:

| Class | Staging ref | Owning ADR |
|-------|-------------|------------|
| FA-RELATIONSHIP | CCR-STAGE-1 | ADR-0118 (Relationships) |
| FA-RELATIONSHIP-AGGREGATE | CCR-STAGE-2 | ADR-0139 (Derived Operational Records) |
| FA-COLLECTION | CCR-STAGE-3 | ADR-0125 (Collections) |
| FA-PERSPECTIVE | CCR-STAGE-4 | ADR-0121 (Perspectives and Lenses) |
| FA-LENS | CCR-STAGE-5 | ADR-0121 (Perspectives and Lenses) |
| FA-ENGRAM | CCR-STAGE-6 | ADR-0122 (Engrams) |
| FA-UNDERSTANDING-EVENT | CCR-STAGE-7 | ADR-0123 (Understanding Events) |

- Register distribution after amendment: **8 implemented · 34 derived · 1 determined · 0 staged** across **43 classes**.
- FA-ASSERTION was not modified beyond the register-level revision advance.
- Historical `deferral_note` prose was left untouched (see execution record §AC-36 interpretation).

## 4. Cohort Realisation Content

Realised surfaces (generated, not hand-written):

- Executable Go contract types per class in `internal/contract/gen/latticecontracts_gen.go`.
- Per-class contract registry entries: field contracts (names, types, cardinality, requiredness), typed-reference targets, enumeration postures.
- Engine-level validator behaviour covering all ten negative rule classes.
- `RecordIdentityField` export supporting register-driven identity resolution (see §6).
- Fixtures per class in `tests/fixtures/generated/` (81 fixtures total).
- Class documentation pages `FA-RELATIONSHIP.md` … `FA-UNDERSTANDING-EVENT.md` in `docs/contracts/generated/`.
- Crosswalk and manifest regenerated; all seven FA rows now record `generation: active`.

Cohort dimensions, verified twice (register YAML parse and generated contract entries — identical):

| Class | Fields | Invariants |
|-------|--------|-----------|
| FA-RELATIONSHIP | 16 | 4 |
| FA-RELATIONSHIP-AGGREGATE | 6 | 4 |
| FA-COLLECTION | 13 | 4 |
| FA-PERSPECTIVE | 9 | 4 |
| FA-LENS | 10 | 5 |
| FA-ENGRAM | 20 | 6 |
| FA-UNDERSTANDING-EVENT | 19 | 5 |
| **Cohort total** | **93** | **32** |

Field fidelity: every registered field is present in the generated contract with no omission and no fabrication; generated field-contract counts equal register field counts for every class.

## 5. Typed-Reference Realisation

Typed references resolved and emitted as recorded:

| Field | Class | Typed targets | Posture |
|-------|-------|---------------|---------|
| Participants | FA-RELATIONSHIP | FA-ASSERTION, FA-ENGRAM | two-or-more (MinCount 2) |
| Evidence | FA-RELATIONSHIP | FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM | open set |
| Contradictions | FA-RELATIONSHIP | FA-RELATIONSHIP | open set |
| Perspective Context | FA-RELATIONSHIP | FA-PERSPECTIVE | open set |
| Derived From | FA-RELATIONSHIP | FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM | open set |
| Outgoing/Incoming relationships | FA-RELATIONSHIP-AGGREGATE | FA-RELATIONSHIP | recorded sets |
| Linked Artefact Reference | FA-RELATIONSHIP-AGGREGATE | untyped | exactly-one |
| Understanding Event | FA-ENGRAM | FA-UNDERSTANDING-EVENT | exactly-one |
| Candidate Outputs | FA-UNDERSTANDING-EVENT | FA-ASSERTION, FA-RELATIONSHIP | open set |

Null-member handling follows the 4:0 posture: a null entry inside a reference set violates E-REF-TYPING (nulls are silently tolerated only where the field is not ExactlyOne; exactly-one reference fields reject nulls).

## 6. Scope-Relevant Correction (Disclosed)

During cohort execution, one provider-adjacent correction was required and applied at root cause:

`internal/store/envelope.go` — envelope identity extraction (`objectIdentity`) now resolves the IR-1 record identity per class via the generated engine's `RecordIdentityField` export, after the legacy literal-`Id` path (which remains first and byte-identical for FA-ASSERTION).

Rationale: FA-RELATIONSHIP-AGGREGATE's canonical identity field is `Aggregate Identity` (ADR-0139 D-3), not `Id`. The pre-existing store-level convention assumed a literal `Id` field — a convention that predated multi-class realisation and diverged from the register. Under ADR-0140 D-11 (divergence resolves to the register), the store convention was subordinated to the register; identity is now IR-1-per-ADR driven.

Consequence: the aggregate positive fixture (and any future class whose canonical identity is not `Id`) persists and retrieves correctly across all providers. No provider capability was added; no provider behaviour outside identity extraction changed. This is the sole provider-adjacent change in the work unit and is recorded in the observation register.

## 7. Negative Coverage Achieved

The realised cohort is exercised against the full ten-rule error taxonomy, class-specifically where the class surface permits:

- E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-ENUM-MEMBERSHIP, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION — all classes.
- E-REF-TYPING (untyped / wrong-type / embedded / null) — all classes with typed reference surfaces (FA-RELATIONSHIP, FA-RELATIONSHIP-AGGREGATE, FA-ENGRAM, FA-UNDERSTANDING-EVENT).
- MinCount two-or-more violation (E-CARDINALITY) — FA-RELATIONSHIP Participants.
- FA-RELATIONSHIP reference negatives intentionally report E-REF-TYPING as the first rule (anchor selection prefers a targeted set without a minimum — see execution record observations).

## 8. Acceptance Boundary Status

All strong acceptance criteria AC-1..AC-41 are reported satisfied; the evidence matrix E-1..E-18 is complete. Full dispositions are recorded in D-8 Execution Record. The completion statement is reported demonstrably true (D-8 §5).

## 9. Posture

- ECOS-F:4 remains OPEN. ECOS-F:4:1 is submitted, not self-accepted.
- ECOS-F:4:2..4:6 remain uncommissioned. Serial commissioning remains in force.
- All thirteen standing pauses remain unlifted.
- CP-1 and M-2 remain tranche-level targets; this work unit contributes toward both.
