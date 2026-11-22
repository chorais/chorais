# ECOS-F:3:2
# Execution Record — F-A Knowledge Cohort Derivation

## Status

Execution Record — Submitted For Authority Disposition

## Work Unit

```text
ECOS-F:3:2
F-A Knowledge Cohort Derivation
```

Commissioned under the ECOS-F:3 Charter following acceptance of ECOS-F:3:1
(Register Audit & Derivation Baseline). Citation tags carried verbatim from
the commission: 【1-70c714】【2-dce339】【3-f042e4】【4-9538cf】

## Execution Summary

The seven F-A knowledge-cohort classes were derived from their owning-ADR
responsibility tables and promoted in the register from
`class-level-staged` to a newly-introduced `field-level-derived` status, in
the mandatory derivation order. 93 fields and 32 invariants were derived,
each traceable to a ratified owning-record locator. The register revision
was bumped 1 → 2 with revision 1 retained as supported (persistence
compatibility; ECOS-F:2 certified restart behaviour preserved). The
generator was amended so its emitted provenance prose remains truthful
(data-driven derivation counts). All verification surfaces pass.

## Deliverables Index

| Deliverable | Record |
|-------------|--------|
| D-1 FA Relationship Derivation Report | `ECOS-F-3-2-fa-relationship-derivation-report.md` |
| D-2 FA Understanding Derivation Report | `ECOS-F-3-2-fa-understanding-derivation-report.md` |
| D-3 FA Collection Derivation Report | `ECOS-F-3-2-fa-collection-derivation-report.md` |
| D-4 Register Amendment Record | `ECOS-F-3-2-register-amendment-record.md` |
| D-5 Regeneration Report | `ECOS-F-3-2-regeneration-report.md` |
| D-6 Certification Report | `ECOS-F-3-2-certification-report.md` |
| D-7 Results Artefacts | `results/ECOS-F-3-2-derivation-manifest.yaml`, `results/ECOS-F-3-2-verification.yaml` |
| D-8 Execution Record | this record |

---

# Acceptance Criteria Disposition (ECOS-F:3:2-AC1..AC30)

## Derivation Completeness

### ECOS-F:3:2-AC1 — CCR-STAGE-1 possesses a complete field-level derivation

SATISFIED. FA-RELATIONSHIP: 16 fields, 4 invariants, every field carrying
an ADR-0118 D-8/D-1..D-10 locator. D-1 table; register entry
(`fa-knowledge.yaml`, FA-RELATIONSHIP).

### ECOS-F:3:2-AC2 — CCR-STAGE-2 possesses a complete field-level derivation

SATISFIED. FA-RELATIONSHIP-AGGREGATE: 6 fields (ADR-0139 D-3 names
verbatim), 4 invariants, grade retained-operational with updated basis.
D-1; register entry.

### ECOS-F:3:2-AC3 — CCR-STAGE-3 possesses a complete field-level derivation

SATISFIED. FA-COLLECTION: 13 fields, 4 invariants; 11-responsibility table
transcribed plus admission-discipline split of Identity into Id/Name/
Description. D-3; register entry.

### ECOS-F:3:2-AC4 — CCR-STAGE-4 possesses a complete field-level derivation

SATISFIED. FA-PERSPECTIVE: 9 fields — exactly the eight ADR-0121 D-2 pos 5
ratified responsibilities; no fields invented beyond them. D-2; register
entry.

### ECOS-F:3:2-AC5 — CCR-STAGE-5 possesses a complete field-level derivation

SATISFIED. FA-LENS: 10 fields — the eight ratified responsibilities plus
Vocabulary per ADR-0121 D-4 pos 1. D-2; register entry.

### ECOS-F:3:2-AC6 — CCR-STAGE-6 possesses a complete field-level derivation

SATISFIED. FA-ENGRAM: 20 fields (D-5's 16 responsibilities with Trust
Metadata corrected per the D-5 source review into four separate fields and
Identity split into Id/Name), 6 invariants. D-2; register entry.

### ECOS-F:3:2-AC7 — CCR-STAGE-7 possesses a complete field-level derivation

SATISFIED. FA-UNDERSTANDING-EVENT: 19 fields per ADR-0123 D-6 table, 5
invariants. D-2; register entry.

### ECOS-F:3:2-AC8 — No F-A class remains partially derived

SATISFIED. All eight F-A classes now carry `field_derivation: complete` or
are field-level-implemented (FA-ASSERTION). Register family file: zero
entries with `field_derivation: staged`.

## Evidence Quality

### ECOS-F:3:2-AC9 — Every derived field cites a ratified source

SATISFIED. Every field in all seven derived entries carries an
owning-record locator (owning_determination, derivation_source, per-field
notes/enum_authority). D-1/D-2/D-3 tables reproduce the field-to-locator
mapping.

### ECOS-F:3:2-AC10 — No field is introduced solely through inference

SATISFIED. Every field corresponds to a named responsibility or ratified
sub-structure in its owning table. The only splits (Engram Identity → Id +
Name; Collection Identity → Id + Name + Description) follow the owning
records' own wording ("unique identifier AND human-readable name";
"immutable System Id; queryable Name; human-readable Description").

### ECOS-F:3:2-AC11 — No field is introduced solely through architectural preference

SATISFIED. No convenience fields (timestamps, ordering keys, caches) were
added. The sole operational additions are the owning records' own (Last
Rebuilt, Generated At).

### ECOS-F:3:2-AC12 — Every mandatory field possesses recorded justification

SATISFIED. Required flags follow the owning tables; Purpose (Collection) is
recorded as the only explicitly-mandatory item; single-valued non-empty
admission discipline recorded with the FA-ASSERTION precedent.

### ECOS-F:3:2-AC13 — Every constraint possesses recorded justification

SATISFIED. All 32 invariants cite ADR determinations or IR rules; enum
memberships cite `enum_authority` locators (12 enumerated sets listed in
the D-7 manifest).

### ECOS-F:3:2-AC14 — Every reference surface possesses recorded justification

SATISFIED. All RecordReferenceSet/RecordReference fields cite their owning
determinations; typed_targets recorded only where the owning record names
the participant classes; untyped surfaces (Lens Vocabulary, Event External
Context, Aggregate Linked Artefact Reference) carry recorded rationale for
being untyped.

### ECOS-F:3:2-AC15 — Every derivation remains traceable

SATISFIED. `staging_ref` retained on all seven entries; promotion provenance
recorded in each `derivation_source` ("promoted from CCR-STAGE-N to
field-level derived by ECOS-F:3:2"); crosswalk lists derived classes by
staging ref.

## Register Integrity

### ECOS-F:3:2-AC16 — All amended register entries remain internally consistent

SATISFIED. Family parse succeeds; generation OK; class count 8 actual = 8
declared; crosswalk/manifest regenerate consistently.

### ECOS-F:3:2-AC17 — No unrelated register families are modified

SATISFIED. Only `fa-knowledge.yaml` was structurally amended;
`register.yaml` header revision was bumped (cross-family header, recorded
in D-4 A-1). All other family files untouched.

### ECOS-F:3:2-AC18 — Crosswalk artefacts remain synchronised

SATISFIED. Crosswalk regenerated: derived section lists CCR-STAGE-1..7;
staged total 35; gate empty-diff proves synchronisation.

### ECOS-F:3:2-AC19 — Register generation succeeds

SATISFIED. `go run ./cmd/registergen` → GENERATION: OK.

### ECOS-F:3:2-AC20 — No register drift remains after regeneration

SATISFIED. `go run ./cmd/registergen -verify` → REGENERATION GATE: PASS
(empty diff).

## Verification

### ECOS-F:3:2-AC21 — Regeneration gate passes

SATISFIED. See AC20; re-confirmed after the final source edit.

### ECOS-F:3:2-AC22 — Build passes

SATISFIED. `go build ./...` — clean.

### ECOS-F:3:2-AC23 — Vet passes

SATISFIED. `go vet ./...` — clean (re-run after final edits).

### ECOS-F:3:2-AC24 — Tests pass

SATISFIED. `go test ./...` — all packages ok (assertion, certify, harness,
identity, restart, store/fs, store/postgres, store/sqlite, tests).

### ECOS-F:3:2-AC25 — Certification passes

SATISFIED. `go run ./cmd/certify` → CERTIFICATION: PASS; full matrix and
11/11 fixture matrix recorded in D-6.

### ECOS-F:3:2-AC26 — Generated fixtures remain valid

SATISFIED. Positive fixture validates at revision 2 within supported
revisions [1, 2]; ten negative fixtures rejected with contracted rule
identities; revision-1 fixtures remain supported; revision-99 violation
remains rejected.

## Governance

### ECOS-F:3:2-AC27 — IC-5 results discipline is applied

SATISFIED. Dedicated results artefacts exist
(`results/ECOS-F-3-2-derivation-manifest.yaml`,
`results/ECOS-F-3-2-verification.yaml`); every claim in the deliverables
cites a path and locator.

### ECOS-F:3:2-AC28 — All derivations possess source traceability

SATISFIED. Field-to-locator mapping in D-1/D-2/D-3; staging refs retained;
owning determinations expanded per entry; generator/crosswalk preserve
traceability.

### ECOS-F:3:2-AC29 — No out-of-scope capability work occurs

SATISFIED. No persistence, collection, relationship, discovery,
understanding-runtime, mesh or federation implementation occurred. No
provider was modified. The generator amendment (D-4 A-3) and test amendment
(D-4 A-4) are register-maintenance consequences of the sanctioned
derivation, recorded explicitly, never silently.

### ECOS-F:3:2-AC30 — The completion statement is demonstrably true

SATISFIED. Completion statement:

```text
Every class within the
F-A knowledge cohort
possesses a complete,
traceable and ratified
field-level derivation.
```

Evidence: all seven staged classes promote with complete field surfaces
citing owning ADR responsibility tables; `field_derivation: complete` on
all seven; zero remaining staged entries in the family; regeneration,
build, vet, tests and certification all pass.

---

# Success Criteria Position

| SC | Position |
|----|----------|
| SC-1 F-A cohort completely derived | Achieved — 7/7 staged classes promoted |
| SC-2 Root dependency chain discharged | Achieved — CCR-STAGE-1 and CCR-STAGE-6 (3:1 critical path) derived; reference dependencies recorded |
| SC-3 First field-level knowledge-model family complete | Achieved — F-A is fully derived (1 implemented + 7 derived) |
| SC-4 IC-1 measurable progress demonstrated | Achieved — 8/43 classes derived-or-better; staged 42 → 35 |
| SC-5 Subsequent work proceeds on F-A semantics | Achieved — completed F-A vocabulary, identity and reference surfaces are register-ratified |

# IC-1 Position (Not Discharged)

IC-1 is not discharged by this work unit. 35 staged classes remain
(CCR-STAGE-8..42 and the F-F/FABRIC staged set). IC-1 advances from
BASELINED to measurable partial discharge: the F-A cohort (cohort 1 of the
accepted derivation sequence) is complete.

# Governance Declarations

```text
No contract amendment beyond the sanctioned derivation occurred
  (revision bump + F-A entries; recorded in D-4).
No provider modification occurred.
No register class outside F-A was modified.
No owning ADR was modified (chorais/docs/adr read-only).
No successor work unit was commenced.
No self-acceptance is recorded — disposition is reserved to the Authority.
```

# Submission

ECOS-F:3:2 is submitted to the Authority for disposition determination,
together with the user-directed DECOR reconciliation of DECOR-ECOS.9
(refresh 33, recorded in `DECOR.md` and mirrored to
`.fugue/state/ecos/tranche-decor.md`).

## End Of Execution Record
