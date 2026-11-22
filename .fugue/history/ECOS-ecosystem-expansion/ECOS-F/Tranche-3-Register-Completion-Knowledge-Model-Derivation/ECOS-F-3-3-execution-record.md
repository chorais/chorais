# ECOS-F:3:3
# Execution Record — F-C Lifecycle & Preservation Cohort Derivation

## Status

Execution Record — Submitted For Authority Disposition

## Work Unit

```text
ECOS-F:3:3
F-C Lifecycle & Preservation Cohort Derivation
```

Commissioned under the ECOS-F:3 Charter following acceptance of ECOS-F:3:1
(Register Audit & Derivation Baseline) and ECOS-F:3:2 (F-A Knowledge Cohort
Derivation). Citation tags carried verbatim from the commission:
【1-3e1e89】【2-8ca4b8】【3-784545】

## Execution Summary

The nine F-C lifecycle-and-preservation classes were derived from their
owning-ADR responsibility tables (ADR-0136 D-1/D-2/D-3/D-4/D-8/D-9/D-11 and
the ACA-09 D-8 crosswalk for Phase 1; ADR-0137 D-3/D-4/D-5/D-7/D-9/D-10 for
Phase 2) and promoted in the register from `class-level-staged` to
`field-level-derived`, in the mandatory Phase 1 → Phase 2 order. 57 fields,
34 invariants and 5 enumerated sets were derived, each traceable to a
ratified owning-record locator. Owning-determination pins were established
for the five Phase 2 classes that previously carried only responsibility-
table citations (OBS-3). The register revision was bumped 2 → 3 with
revisions 1 and 2 retained as supported (persistence compatibility;
ECOS-F:2 certified restart behaviour and the ECOS-F:3:2 revision-2
interchange posture preserved). No generator or test amendment was
required — the ECOS-F:3:2 data-driven machinery absorbed the promotions
automatically. All verification surfaces pass.

## Deliverables Index

| Deliverable | Record |
|-------------|--------|
| D-1 Lifecycle-State Derivation Report | `ECOS-F-3-3-lifecycle-state-derivation-report.md` |
| D-2 Lifecycle-Handling Derivation Report | `ECOS-F-3-3-lifecycle-handling-derivation-report.md` |
| D-3 Recovery & Preservation Derivation Report | `ECOS-F-3-3-recovery-preservation-derivation-report.md` |
| D-4 Register Amendment Record | `ECOS-F-3-3-register-amendment-record.md` |
| D-5 Regeneration Report | `ECOS-F-3-3-regeneration-report.md` |
| D-6 Certification Report | `ECOS-F-3-3-certification-report.md` |
| D-7 Results Artefacts | `results/ECOS-F-3-3-derivation-manifest.yaml`, `results/ECOS-F-3-3-verification.yaml` |
| D-8 Execution Record | this record |

---

# Required Activities Coverage (A-1..A-10)

## A-1 — Review accepted ECOS-F:3:1 audit outputs

DONE. The accepted audit baseline (ECOS-F-3-1-ccr-stage-inventory,
dependency map, readiness assessment, sequencing report) was used as the
authority for class identities, staging refs, readiness classifications
and derivation order. The S15/S16 inventory identities were used verbatim;
the critical-path status of CCR-STAGE-15 governed Phase 1 ordering.

## A-2 — Review accepted ECOS-F:3:2 derivation outcomes for dependency consistency

DONE. The F-A cohort's accepted register revision (2), status vocabulary
(`field-level-derived`), structural conventions (staging_ref retention,
deferral-note discipline, metadata-field pattern) and data-driven
generator machinery were carried forward unchanged. No F-A entry was
modified.

## A-3 — Review ADR-0136 lifecycle authority sources

DONE. ADR-0136 D-1 (six-state model, nine-signal set, six negations,
governance-record exemption), D-2 (Dark tier, terminality), D-3
(classification rows and closing rule), D-4 (governance/authority record
persistence), D-8 (never-recomputes list), D-9 (retention/deletion, F12-OQ3
resolution) and D-11 (governance-bound transitions) were verified verbatim
before derivation, together with the ACA-09 D-8 crosswalk (Engram lifecycle
plane separation).

## A-4 — Review ADR-0137 preservation and recovery authority sources

DONE. ADR-0137 D-3 (snapshot model, six layers, negations), D-4 (backup
doctrine, fail-closed verification gates), D-5 (recovery mechanics,
restoration sequence, partial-recovery posture), D-7 (rehydration act
record, never-list), D-8 (regeneration act records), D-9 (drift detection,
F12-OQ5 discipline-determined; CAND-0144-NQ1 deferred unowned), D-10
(retention enforcement, fail-closed toward preservation) and D-12 (R-2
binding) were verified verbatim before derivation.

## A-5 — Derive lifecycle-state fields

DONE. CCR-STAGE-15: 6 fields / 5 invariants, six-state enum verbatim.
(D-1.)

## A-6 — Derive lifecycle-handling fields

DONE. CCR-STAGE-16: 6 fields / 4 invariants; the deletion metadata triple
verbatim; terminality, dark-governance and no-resurrection invariants.
Commission label mapping disclosed (see Observation Routing). (D-1, D-2.)

## A-7 — Derive preservation and recovery fields

DONE. CCR-STAGE-17..23: 45 fields / 25 invariants across the seven Phase 2
classes; snapshot manifest and layer surfaces, verification gate,
recovery outcome with the never-recomputes list as invariant, rehydration
act record, drift observation (CAND-0144-NQ1 recorded deferred unowned),
retention enforcement (ternary posture enum). (D-3.)

## A-8 — Record invariants and constraints

DONE. 34 invariants total, every one carrying an owning-determination
locator; five enum sets with `enum_authority` citations; all
retention/preservation/recovery constraints carry cited justification
(AC15-AC17).

## A-9 — Amend register entries and regenerate artefacts

DONE. Nine entries promoted in the mandated order; revision 2 → 3 with
supported revisions [1, 2, 3]; full regeneration battery executed —
GENERATION: OK, gate PASS (empty diff), all generated artefacts updated by
the generator (D-5).

## A-10 — Execute verification and certification workflows

DONE. Build PASS, vet PASS, tests PASS (all packages), certification PASS
at revision 3 with the full matrix and 11/11 fixture matrix (D-6).

---

# Observation Routing

## OBS-3 — Owning-determination pins (S19-S23)

Five Phase 2 register entries previously cited the ADR-0137 responsibility
table without a determination pin. Pins were established at derivation per
the ECOS-F:3:1 standard (S19 → D-4; S20 → D-5 with ADR-0136 D-8; S21 → D-7;
S22 → D-9; S23 → D-10), with pin provenance recorded in each entry's
`derivation_source`. No pin was invented; each is grounded in the owning
ADR's determination text. Recorded in D-3 (pins table) and D-7.

## OBS-4 — Regeneration act-record class gap

ADR-0137 D-8 ratifies regeneration act records (R-2; regeneration without
an act record is prohibited), but no register class exists for them in the
declared F-C inventory (`class_count_declared: 9`, fixed — the inventory
cannot be expanded inside this work unit's boundary). The duty is
currently carried inside FC-RECOVERY-OUTCOME-RECORDS (Restored Layers:
"regeneration recorded per ADR-0137 D-8") and FC-SNAPSHOT-LAYER-RECORDS
INV-2 (drift detection applies to regenerated Engrams).

Routing: a dedicated register class, or an explicit determination that
regeneration act records live within an existing class, is routed to
**register maintenance / a future authority act**. Not discharged by this
work unit; not silently absorbed; not represented as implemented capability.

## Commission label mapping (S16)

The commission's Phase 1 sequence labels CCR-STAGE-16
"FC-LIFECYCLE-HANDLING-RECORDS"; the accepted ECOS-F:3:1 inventory maps
CCR-STAGE-16 to register class **FC-DARK-TIER-DELETION-RECORDS** (ADR-0136
D-9), the identity the register has carried since ADR-0140 D-2. Derivation
was performed under the registered identity; the variance is recorded in
D-1 (Commission Label Mapping section) with no register rename performed
and no silent relapse.

## Derivation-time structural disclosures

Recorded verbatim in register notes and in D-3:

```text
FC-SNAPSHOT-LAYER-RECORDS  Manifest Reference typed binding — not a
                           separately enumerated D-3 manifest element;
                           required by ADR-0137 D-5 completeness-verification
                           duties.
FC-VERIFICATION-GATE-
RECORDS                    Backup Reference as Text locator — backup packages
                           are preservation artefacts, not register classes
                           (ADR-0116 D-5 precedent); no register class to
                           type against.
FC-VERIFICATION-GATE-
RECORDS / FC-RECOVERY-
OUTCOME-RECORDS /
FC-RETENTION-ENFORCEMENT-
RECORDS                    Binary/ternary outcome enums derived from ratified
                           postures (D-4 fail-closed eligibility; D-5
                           partial-recovery posture; D-10 enforcement
                           boundaries) — authority cited per enum in
                           enum_authority.
```

---

# Verification Outputs (final confirmation run)

```text
go run ./cmd/registergen          GENERATION: OK
go run ./cmd/registergen -verify  REGENERATION GATE: PASS (empty diff)
go build ./...                    PASS
go vet ./...                      PASS
go test ./...                     PASS (assertion, certify, harness,
                                  identity, restart, store/fs,
                                  store/postgres, store/sqlite, tests)
go run ./cmd/certify              CERTIFICATION: PASS (revision 3,
                                  43 classes, 11/11 fixtures)
```

---

# Acceptance Criteria Disposition (ECOS-F:3:3-AC1..AC30)

## Derivation Completeness

### AC1 — CCR-STAGE-15 possesses a complete field-level derivation
SATISFIED. FC-LIFECYCLE-STATE-RECORDS: 6 fields / 5 invariants, six-state
enum verbatim. D-1; register entry.

### AC2 — CCR-STAGE-16 possesses a complete field-level derivation
SATISFIED. FC-DARK-TIER-DELETION-RECORDS: 6 fields / 4 invariants,
metadata triple verbatim. D-1/D-2; register entry.

### AC3 — CCR-STAGE-17 possesses a complete field-level derivation
SATISFIED. FC-SNAPSHOT-MANIFEST: 8 fields / 4 invariants. D-3; register
entry.

### AC4 — CCR-STAGE-18 possesses a complete field-level derivation
SATISFIED. FC-SNAPSHOT-LAYER-RECORDS: 5 fields / 3 invariants; six-layer
enum verbatim. D-3; register entry.

### AC5 — CCR-STAGE-19 possesses a complete field-level derivation
SATISFIED. FC-VERIFICATION-GATE-RECORDS: 6 fields / 3 invariants. D-3;
register entry.

### AC6 — CCR-STAGE-20 possesses a complete field-level derivation
SATISFIED. FC-RECOVERY-OUTCOME-RECORDS: 7 fields / 4 invariants;
never-recomputes invariant verbatim. D-3; register entry.

### AC7 — CCR-STAGE-21 possesses a complete field-level derivation
SATISFIED. FC-REHYDRATION-RECORDS: 6 fields / 3 invariants; D-7 act-record
contents verbatim. D-3; register entry.

### AC8 — CCR-STAGE-22 possesses a complete field-level derivation
SATISFIED. FC-DRIFT-OBSERVATION-RECORDS: 6 fields / 3 invariants;
CAND-0144-NQ1 recorded deferred unowned. D-3; register entry.

### AC9 — CCR-STAGE-23 possesses a complete field-level derivation
SATISFIED. FC-RETENTION-ENFORCEMENT-RECORDS: 7 fields / 5 invariants;
dark-record handling invariant recorded. D-3; register entry.

### AC10 — No F-C cohort class remains partially derived
SATISFIED. All nine entries carry `field_derivation: complete`; zero
remaining `field_derivation: staged` entries in the family.

## Evidence Quality

### AC11 — Every derived field cites a ratified source
SATISFIED. Every field carries an owning-record locator
(owning_determination, derivation_source, per-field notes/enum_authority).
D-1/D-2/D-3 tables reproduce the mapping.

### AC12 — No field is introduced solely through inference
SATISFIED. Every field corresponds to a ratified determination element or
disclosed structural judgment grounded in a ratified duty (Manifest
Reference; Backup Reference locator).

### AC13 — No lifecycle concept is introduced without authority
SATISFIED. The six-state enum, signal set, negations and exemption are
ADR-0136 D-1 verbatim; no transition semantics invented.

### AC14 — No preservation concept is introduced without authority
SATISFIED. Snapshot layers, gate doctrine, recovery mechanics, rehydration
contents, drift discipline and enforcement boundaries are ADR-0137 D-3/
D-4/D-5/D-7/D-9/D-10 verbatim in intent.

### AC15 — Every invariant possesses cited justification
SATISFIED. All 34 invariants cite ADR determinations or IR rules.

### AC16 — Every lifecycle transition constraint possesses cited justification
SATISFIED. Governance-bound transition posture (D-11), signal read-only
doctrine (D-1) and plane separation (ACA-09 D-8) carry locators.

### AC17 — Every retention, preservation or recovery constraint possesses cited justification
SATISFIED. Fail-closed eligibility (D-4), never-recomputes (D-5/D-8),
no-synthesis (D-5), dark handling (D-9/D-10), enforcement boundaries
(D-10) all carry locators.

### AC18 — All derivations remain traceable to owning ADR decisions
SATISFIED. Per-entry owning_determination pins (OBS-3) and per-field
locators; staging refs retained.

## Register Integrity

### AC19 — All amended register entries remain internally consistent
SATISFIED. Family parse succeeds; generation OK; class count 9 actual = 9
declared.

### AC20 — No unrelated family is modified
SATISFIED. Only `fc-lifecycle-preservation.yaml` structurally amended;
`register.yaml` header bumped (cross-family header, recorded in D-4 A-1).
fa-knowledge.yaml and all other families untouched.

### AC21 — Crosswalk artefacts remain synchronised
SATISFIED. Crosswalk regenerated: derived section lists CCR-STAGE-1..7 and
CCR-STAGE-15..23; staged total 26; gate empty-diff proves synchronisation.

### AC22 — The register remains generation-valid
SATISFIED. `go run ./cmd/registergen` → GENERATION: OK.

### AC23 — No regeneration drift remains
SATISFIED. `go run ./cmd/registergen -verify` → REGENERATION GATE: PASS
(empty diff).

## Verification

### AC24 — Regeneration gate passes
SATISFIED. See AC23; re-confirmed after final edit and again before
submission.

### AC25 — Build passes
SATISFIED. `go build ./...` — clean.

### AC26 — Vet passes
SATISFIED. `go vet ./...` — clean.

### AC27 — Tests pass
SATISFIED. `go test ./...` — all packages ok.

### AC28 — Certification passes
SATISFIED. `go run ./cmd/certify` → CERTIFICATION: PASS; full matrix and
11/11 fixture matrix recorded in D-6.

## Governance

### AC29 — IC-5 results-capture discipline is applied
SATISFIED. Dedicated results artefacts exist
(`results/ECOS-F-3-3-derivation-manifest.yaml`,
`results/ECOS-F-3-3-verification.yaml`); every claim in the deliverables
cites a path and locator.

### AC30 — The completion statement is demonstrably true
SATISFIED. Completion statement:

```text
Every class within the
F-C Lifecycle and
Preservation cohort
possesses a complete,
traceable and ratified
field-level derivation.
```

Evidence: all nine staged classes promote with complete field surfaces
citing owning ADR determination tables; `field_derivation: complete` on
all nine; zero remaining staged entries in the family; regeneration,
build, vet, tests and certification all pass.

---

# Success Criteria Position

| SC | Position |
|----|----------|
| SC-1 F-C cohort completely derived | Achieved — 9/9 staged classes promoted |
| SC-2 Lifecycle semantics field-level defined | Achieved — six-state model, signals, negations, exemption at field level (S15); deletion/dark handling at field level (S16) |
| SC-3 Preservation semantics field-level defined | Achieved — snapshot, gate, recovery, rehydration, drift, enforcement surfaces at field level (S17-S23) |
| SC-4 Critical-path CCR-STAGE-15 discharged | Achieved — 3:1 critical path reduced to CCR-STAGE-41 |
| SC-5 Governance-family work may proceed on lifecycle foundations | Achieved — F-C semantics register-ratified; D-3/D-4 handling surfaces available to FB-family derivations |

# IC-1 Position (Not Discharged)

IC-1 is not discharged by this work unit. 26 staged classes remain
(CCR-STAGE-8..14, CCR-STAGE-24..42 and the F-F/FABRIC staged set). IC-1
advances from 8/43 to **17/43 classes derived-or-better** (1 implemented +
16 derived). Two of the accepted 3:1 critical-path families' dependencies
are discharged (CCR-STAGE-1, -6, -15); CCR-STAGE-41 remains.

# Governance Declarations

```text
No contract amendment beyond the sanctioned derivation occurred
  (revision bump + F-C entries; recorded in D-4).
No provider modification occurred.
No register class outside F-C was modified.
No owning ADR was modified (chorais/docs/adr read-only).
No capability runtime was implemented (no lifecycle, recovery, snapshot,
  backup, drift-comparison or enforcement runtime — TA-01 D-7/D-8
  exclusions preserved).
No successor work unit was commenced.
No self-acceptance is recorded — disposition is reserved to the Authority.
```

# Submission

ECOS-F:3:3 is submitted to the Authority for disposition determination.
The accepted DECOR reconciliation of record remains refresh 33 (executed
at the ECOS-F:3:2 execution point and accepted by the ECOS-F:3:2
acceptance determination D-6); no new DECOR refresh was performed for this
work unit unless the Authority directs one at the disposition point.

## End Of Execution Record
