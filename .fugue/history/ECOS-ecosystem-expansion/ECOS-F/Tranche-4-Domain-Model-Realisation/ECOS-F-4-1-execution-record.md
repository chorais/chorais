# ECOS-F:4:1 — D-8 Execution Record

## Status

Submitted for Authority Acceptance Review. ECOS-F:4:1 is not self-accepted.

## 1. Commission

- **Tranche**: ECOS-F:4 Domain Model Realisation (OPEN; approved charter `ECOS-F-4-charter.md`).
- **Work unit**: ECOS-F:4:1 FA Cohort Realisation — commissioned by authority act; first realisation cohort; dependency ECOS-F:4:0 ACCEPTED & CLOSED.
- **Milestone relationship**: contribution toward M-2 (42 executable classes + 1 determined-no-derivation class verified absent = 43/43 dispositioned-or-better).
- **Certification relationship**: contribution toward CP-1.

## 2. Executed Activities

1. **Register amendment** — `contracts/register.yaml` revision 6 → 7; `supported_revisions: [1..7]`; `contracts/families/fa-knowledge.yaml`: FA-RELATIONSHIP, FA-RELATIONSHIP-AGGREGATE, FA-COLLECTION, FA-PERSPECTIVE, FA-LENS, FA-ENGRAM and FA-UNDERSTANDING-EVENT (CCR-STAGE-1..7) promoted to `field-level-implemented` / `active`. Distribution: 8 implemented · 34 derived · 1 determined · 0 staged · 43 total.
2. **Cohort realisation** — generated executable artefacts for all seven classes (types, field contracts, validator surfaces, typed references, fixtures, tests, crosswalk, manifest, class pages) via the 4:0-hardened pipeline.
3. **Field & invariant mapping** — 93 fields / 32 invariants generated and verified; per-class counts match the register exactly (verified against register YAML and generated contract entries).
4. **Typed-reference resolution** — Participants (two-or-more, MinCount 2), Evidence, Contradictions, Perspective Context, Derived From, aggregate in/out sets, Engram→Understanding Event exactly-one, Candidate Outputs.
5. **Store identity correction** — `internal/store/envelope.go` `objectIdentity` resolves IR-1 identity per class via `gen.RecordIdentityField` after the legacy literal-`Id` path. Root cause: aggregate canonical identity is `Aggregate Identity` (ADR-0139 D-3); the store-level `Id` convention predated multi-class realisation and diverged from the register. ADR-0140 D-11: divergence resolves to the register. No provider capability added.
6. **Fixture generation** — 81 fixtures (8 accepted / 73 rejected) across all ten rule classes with class-specific reference and min-count negatives.
7. **Test surface truthing** — frozen FA-ASSERTION-era constants in seven test files replaced with register-derived counts (D-4 §3).
8. **Gate battery** — build, vet, tests, regeneration verify, determinism double-run, certification, SD-1 restart (filesystem + sqlite, two-phase separate processes): all PASS (D-6).
9. **Repository-truth inspection** — full, non-sampled (D-7), including shadow-implementation search (clean).

## 3. Change Surface

| File | Change |
|------|--------|
| `contracts/register.yaml` | Revision 7; supported_revisions [1..7] |
| `contracts/families/fa-knowledge.yaml` | 7 classes → implemented/active; derivation content untouched |
| `internal/registergen/generate.go` | Engine extensions: fmt import; `MinCount` on fieldContract; scalar types incl. VocabularyReference/Magnitude/TemporalInstant; `RecordReference` case with null handling; MinCount enforcement in Sequence/RecordReferenceSet without early return; `minCountOf`, `kebab`; class-aware fixture value functions (FA-ASSERTION delegates to legacy); `emitRegistryEntry` MinCount for two-or-more; `scalarFieldTypes` extension; anchors `minCountKey`/`nullRefKey`/`unknownKey`; negative kinds `min-count`, `ref-null`; `RecordIdentityField` export |
| `internal/contract/gen/latticecontracts_gen.go` | Regenerated — 687 lines; 8 types + `RecordReference`; 8 registry entries |
| `docs/contracts/generated/` | 10 files regenerated (7 class pages new; crosswalk 103 lines; manifest 119 lines) |
| `tests/fixtures/generated/` | 82 files (81 fixtures + index) |
| `internal/store/envelope.go` | Register-driven identity extraction (disclosed correction) |
| `internal/registergen/generate_test.go` | Live derivation-count and revision-envelope tests |
| `tests/revision_envelope_test.go` | Acceptance loop [1..7]; rejection {0,8,99}; `loadRegisterHeader` |
| `internal/certify/certify_test.go` | Live index-count assertions |
| `internal/store/sqlite/sqlite_test.go`, `internal/store/postgres/postgres_test.go` | Counts from `loadIndex` |
| `internal/harness/harness_test.go` | Positive count from `countIndexExpectations` |
| `internal/restart/restart_test.go` | Counts from `loadGeneratedIndex`; all positives checked |

## 4. Acceptance Criteria Disposition (AC-1..AC-41)

### Realisation completeness

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-1 | Every commissioned FA class has executable generated artefacts | **Satisfied** — 7/7 classes realised (D-2 §2) |
| AC-2 | No commissioned FA class remains unrealised | **Satisfied** — CCR-STAGE-1..7 all `field-level-implemented`/`active` |
| AC-3 | No partially realised FA implementation remains | **Satisfied** — every field, invariant, typed reference and negative rule class realised per class |
| AC-4 | Every realised class appears in the register-to-type crosswalk | **Satisfied** — crosswalk regenerated, 8 FA rows `generation: active` with staging refs |
| AC-5 | Every realised class appears in manifest outputs where applicable | **Satisfied** — manifest records 8 classes field-level implemented |

### Field fidelity

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-6 | All registered FA fields are represented | **Satisfied** — 93/93 cohort fields generated |
| AC-7 | No registered FA field is omitted | **Satisfied** — per-class counts identical register↔engine (two independent counts) |
| AC-8 | No field is fabricated beyond the accepted register | **Satisfied** — engine emits register fields only; certification DRIFT gate PASS |
| AC-9 | Field mappings are evidenced | **Satisfied** — D-2 §2, D-1 §4 |

### Invariant fidelity

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-10 | All registered FA invariants are represented | **Satisfied** — 32/32 cohort invariants mapped (16/4, 6/4, 13/4, 9/4, 10/5, 20/6, 19/5 per class; validator enforcement + negative fixtures) |
| AC-11 | No registered FA invariant is omitted | **Satisfied** — per-class invariant counts match register |
| AC-12 | No unratified invariant is introduced | **Satisfied** — generator emits register content only; no hand-authored invariant |
| AC-13 | Invariant mappings are evidenced | **Satisfied** — negative fixtures exercise invariant-bearing rules per class |

### Generated surface quality

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-14 | Generated artefacts compile successfully | **Satisfied** — BUILD PASS |
| AC-15 | Generated artefacts pass validation | **Satisfied** — vet PASS; 81/81 fixture verdicts correct |
| AC-16 | Generated artefacts are traceable to register sources | **Satisfied** — DO NOT EDIT headers cite Register Revision 7; crosswalk maps class↔ADR↔staging ref |
| AC-17 | Fixture surfaces are generated and evidenced | **Satisfied** — 81 fixtures + index (D-4 §2) |
| AC-18 | Test surfaces are generated and evidenced | **Satisfied** — 7 test files register-truthed; `go test ./...` all PASS |
| AC-19 | Generated outputs remain deterministic | **Satisfied** — double-run byte-identical |

### Regeneration integrity

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-20 | Regeneration verification PASS | **Satisfied** — `REGENERATION GATE: PASS (empty diff)` |
| AC-21 | Regeneration produces empty diff | **Satisfied** — same; certification leg independently confirms |
| AC-22 | Repeat-run corroboration proves byte-identical output | **Satisfied** — DETERMINISM-PASS |
| AC-23 | No regeneration drift exists | **Satisfied** — DRIFT gate PASS |

### Certification

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-24 | Build PASS | **Satisfied** |
| AC-25 | Vet PASS | **Satisfied** |
| AC-26 | Test PASS | **Satisfied** — all packages |
| AC-27 | Certification PASS | **Satisfied** — full battery (D-6 §2) |
| AC-28 | Crosswalk verification PASS | **Satisfied** — regenerated, certification-verified |
| AC-29 | Manifest verification PASS | **Satisfied** — regenerated, certification-verified |

### Repository truth

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-30 | Repository-truth inspection is complete | **Satisfied** — all packages, all artefacts (D-7 §2) |
| AC-31 | Inspection is non-sampled | **Satisfied** — full inspection, no sampling |
| AC-32 | Documentation is not counted as implementation | **Satisfied** — class pages recorded as documentation; implementation claims cite code only |
| AC-33 | No architectural substitution occurs | **Satisfied** — D-7 §3.2/§4 separates realised, deferred and documentation-only states |
| AC-34 | Shadow-implementation search is clean | **Satisfied** — 5 comment-level hits, all benign (D-7 §5) |

### Governance

| AC | Criterion | Disposition |
|----|-----------|-------------|
| AC-35 | No non-FA cohort is realised | **Satisfied** — change surface touches FA family only; crosswalk shows 35 non-FA classes unchanged |
| AC-36 | No register mutation occurs | **Satisfied** — see interpretation below |
| AC-37 | No accepted derivation evidence is altered | **Satisfied** — field/invariant/derivation content untouched; only status and generation posture advanced |
| AC-38 | IC-5 discipline is maintained | **Satisfied** — D-1..D-8 produced; results captured with evidence |
| AC-39 | All observations receive explicit disposition or destination | **Satisfied** — D-8 §7 observation register |
| AC-40 | No standing pause is lifted | **Satisfied** — all thirteen pauses unlifted |
| AC-41 | The completion statement is demonstrably true | **Satisfied** — §5 below |

### AC-36 interpretation (recorded)

"No register mutation" protects accepted **derivation content** — fields, invariants, typed references, enumeration postures, derivation sources, determinations, ownership and historical provenance. Advancing class **status** (`field-level-derived` → `field-level-implemented`) and **generation posture** (`deferred` → `active`), and advancing the register **revision envelope** (6 → 7 with backward compatibility), is the charter-mandated realisation mechanism (ECOS-F:4-AC16) — it is the register recording reality, not mutation of accepted content. Historical `deferral_note` prose was deliberately left untouched for exactly this reason; its staleness is recorded as an observation, not corrected in place.

## 5. Completion Statement

Commissioned completion statement (verbatim from the ECOS-F:4:1 commissioning authority act):

> Every commissioned FA cohort class has been realised as executable, traceable, certified and regenerable software artefacts preserving the accepted Register Revision 6 field and invariant definitions, with complete repository-truth evidence, no register mutation, no scope violation and no regression of certified programme posture.

**Truth statement**: the submitting agent reports this statement demonstrably true. Each clause is evidenced: *executable* — compiled types, validator surfaces, providers admit/reject correctly; *traceable* — crosswalk and DO-NOT-EDIT provenance headers; *certified* — full battery PASS at Revision 7; *regenerable* — empty-diff and byte-identical double-run; *preserving field and invariant definitions* — 93/32 exact per-class match; *repository-truth evidence* — D-7 full non-sampled inspection; *no register mutation* — per AC-36 interpretation above; *no scope violation* — AC-35/AC-40; *no regression* — FA-ASSERTION surfaces byte-identical to the Revision 6 baseline apart from the mandated revision line. Final adjudication is reserved to the Authority.

## 6. Deliverables Index

| Deliverable | File |
|-------------|------|
| D-1 | `ECOS-F-4-1-fa-cohort-realisation-report.md` |
| D-2 | `ECOS-F-4-1-generated-artefact-inventory.md` |
| D-3 | `ECOS-F-4-1-register-to-type-crosswalk-update.md` |
| D-4 | `ECOS-F-4-1-fixture-and-test-evidence.md` |
| D-5 | `ECOS-F-4-1-regeneration-verification.md` |
| D-6 | `ECOS-F-4-1-certification-report.md` |
| D-7 | `ECOS-F-4-1-repository-truth-report.md` |
| D-8 | `ECOS-F-4-1-execution-record.md` (this file) |

## 7. Observation Register

| Observation | Disposition / Destination |
|-------------|---------------------------|
| OBS-4:1-A — Store envelope identity extraction made register-driven (`gen.RecordIdentityField`); root cause of aggregate conformance failure; the sole provider-adjacent change in the work unit | **Disclosed** — recorded in D-1 §6 and D-7 §3.2; consequence-free for certified posture (certification + restart PASS); no further action |
| OBS-4:1-B — TemporalInstant format enforcement is a bare shape check only | **Deferred to ECOS-F:5** — ADR-0140 D-5 layer-1 scope; destination recorded; not silently lapsed |
| OBS-4:1-C — sqlite `Open()` requires the storage parent directory to pre-exist | **Recorded** — cosmetic; no functional defect; no action in ECOS-F:4 |
| OBS-4:1-D — FA-RELATIONSHIP reference negatives report E-REF-TYPING as first rule (refKey anchor prefers a targeted set without minimum over the two-or-more Participants set, so cardinality does not mask typing violations; MinCount branch reports without early return) | **Recorded** — intentional generator behaviour; documented in D-1 §7 and D-4 §2 |
| OBS-4:1-E — `deferral_note` prose for realised classes now stale (historical ECOS-F:3:2 provenance) | **Recorded, not mutated** — destination: derivation-authority review; AC-36 interpretation applies |

## 8. Posture

- ECOS-F:4:1 is **execution-complete and submitted** — acceptance rests with the Authority.
- ECOS-F:4:2..4:6 remain **uncommissioned**; serial commissioning remains in force.
- CP-1 and M-2 remain tranche-level targets; this work unit contributes toward both and does not itself close anything.
- All thirteen standing pauses remain unlifted. SD-1 operationalised and PASS. IC-1 remains discharged; IC-2 remains closed.
- Transient scratch evidence (`/tmp/ecos-f-4-1-baseline`, `/tmp/lattice-restart-fs41`, `/tmp/lattice-restart-sq41`) has been transcribed into D-5/D-6 and removed from the machine.
