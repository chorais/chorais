# ECOS-F Tranche A — WP-04 Execution Record
# ADR-0140 Contract Foundation

## Status

EXECUTED — COMPLETE

## Authority Basis

Authorised by:

```text
TA-01 D-6

WP-04
ADR-0140 Contract Foundation
```

under Tranche A opening authority:

```text
ACA-07 D-9 / D-10

TA-01
```

Informed by:

```text
ADR-0140 Canonical Lattice Object Schema
ACA-09 D-6 (F-F record-class annotation)
WP-02 Contract Strategy Analysis Report
WP-03 Go Module Initialisation (TSD-1 module path)
```

Execution location: `~/dev/lattice` (independent Lattice repository;
module `github.com/chorais/lattice` per TSD-1).

---

## Purpose (Restated)

Produce the first operational implementation of the Canonical Contract
Register defined by ADR-0140 F-4 and CC-2, establishing:

```text
Generated Contract Types
Generated Validators
Generated Fixtures (positive and negative)
Generated Documentation
Contract Provenance
Regeneration Gate
```

---

## Scope Disposition

### Implemented

```text
FA-ASSERTION — field-level implemented (active generation)
```

Field-level contract derived from the ADR-0116 D-3 responsibility table
(all fourteen responsibility fields) plus `Visibility Classification`
per ADR-0140 D2-3 (reference-carrying; value source ADR-0127; Mesh
reserved inactive per ADR-0136 D-5).

All fourteen D-3 fields plus Visibility Classification are present at
admission; set-valued fields may be empty; singletons must be non-empty
(ADR-0116 "thinner producer records completed to full responsibility
grade at admission"). `Referenced-By-Engrams` is NOT a stored field
(ADR-0116 D-3 note): the association is service-mediated and is enforced
negatively by unknown-field rejection (INV-2).

### Deliberately Deferred (staged, never silently lapsed)

All other register classes are recorded as `class-level-staged` with
`generation: deferred`, per-class derivation mapping (owning ADR +
owning determination + derivation source), `field_derivation: staged`,
and a tracked staging reference `CCR-STAGE-1 … CCR-STAGE-42` (CC-4
discipline). Deferral grounds:

```text
TA-01 D-7 exclusions (Discovery, Understanding, Governance Runtime,
Collections, Relationships, Federation, Mesh, Recovery, Lifecycle
Automation, Background Re-Evaluation)

TA-01 D-8 first-milestone scope (contract → generated type →
filesystem provider → persist/retrieve assertion → validation → test)
```

The full staged register and class crosswalk are generated into
`docs/contracts/generated/crosswalk.md` (CC-3 input).

### Label Discipline (recorded in all register surfaces)

Family `F-F` (ADR-0140) is the Evolution, Maturity & Dissonance family
(ACA-09 D-3/D-4/D-5 annotation; seven classes). The `FF-A/FF-B/FF-C`
identifiers are **Fabric Family** labels from ADR-0142/ADR-0143,
recorded separately under family `FABRIC`. The identical prefix is a
known label collision, documented in the register files, crosswalk and
this record. The governance Canonical Contract Register remains
addendum-only; its FF-\* fabric entries are untouched.

---

## Deliverables Checklist

| Deliverable | Produced | Location (lattice repo) |
|------------|----------|--------------------------|
| Canonical Contract Register | YES | `contracts/register.yaml` |
| F-A Inventory (8 classes) | YES | `contracts/families/fa-knowledge.yaml` |
| F-B Inventory (7 classes) | YES | `contracts/families/fb-governance-trust-bridge.yaml` |
| F-C Inventory (9 classes) | YES | `contracts/families/fc-lifecycle-preservation.yaml` |
| F-D Inventory (6 classes) | YES | `contracts/families/fd-discovery-exchange.yaml` |
| F-E Inventory (3 classes) | YES | `contracts/families/fe-observation.yaml` |
| F-F Inventory (7 classes) | YES | `contracts/families/ff-evolution-maturity-dissonance.yaml` |
| Post-ratification Fabric (FF-A/B/C) | YES | `contracts/families/post-ratification-fabric.yaml` |
| ADR/Determination Crosswalk | YES | `docs/contracts/generated/crosswalk.md` |
| Type Generation Framework | YES | `internal/registergen/` (model.go, generate.go) + `cmd/registergen/` |
| Generated Go Types | YES | `internal/contract/gen/latticecontracts_gen.go` |
| Generated Validators | YES | same file — `ValidateLatticeDocument` layer-1 engine |
| Generated Fixtures | YES | `tests/fixtures/generated/` |
| Positive Fixtures | YES | `assertion-positive-full.yaml` |
| Negative Fixtures | YES | 10 files, see fixture index |
| Validator Acceptance Report | PASS | see Verification below |
| Generated Documentation | YES | `docs/contracts/generated/FA-ASSERTION.md`, `manifest.md` |
| Provenance Header Model | YES | emitted header on every generated artefact |
| Regeneration Workflow | YES | `go run ./cmd/registergen` / `-verify` |
| Build Verification | PASS | see Verification below |
| WP-05 Handoff Package | YES | `docs/WP-05-HANDOFF.md` |

Every family file declares its class count and the loader fails if the
declared count and the found count diverge.

---

## Contract Design Decisions (binding downstream)

1. **Envelope.** Every interchange document carries
   `{revision, type, object}`. Unknown envelope keys → `E-ENVELOPE`;
   unsupported register revision → `E-VERSION`. Unknown revisions are
   structural non-conformance, never silently interpreted (D-7 Y-5;
   WP-02 §6.1 V-3).
2. **Violation taxonomy.** `E-UNKNOWN-FIELD`, `E-MISSING-REQUIRED`,
   `E-CARDINALITY`, `E-REF-TYPING`, `E-ENUM-MEMBERSHIP`,
   `E-MALFORMED-VALUE`, `E-YAML-PROFILE`, `E-VERSION`, `E-ENVELOPE`.
3. **Value-carrying enums** (only where a D-6 ratified closed set
   exists): `Fact Status` ∈ {Supposed, Accepted, Evidenced, Authorised,
   Incontrovertible} (ADR-0115 F1-D5; ladder semantics ADR-0117 D-2);
   `Provenance` ∈ {Declared, Inferred, Correlated, Experiential,
   External} (ADR-0116 D-3). Both value-carrying AND reference-carrying
   carriage are canonical forms (D-6).
4. **Not closed enumerations — never value-carried:** `Behaviour`
   (profiles not ratified as a D-6 closed set; membership deferred to
   CAND-0118) and `Visibility Classification` (reference-carrying; value
   source ADR-0127; membership deferred; Mesh reserved inactive per
   ADR-0136 D-5). Registry Owns Meaning precedence is absolute (D-6).
5. **References never embed (IR-3; ADR-0116 D-4).** RecordReferenceSet
   entries are mappings of exactly `{target_class, identifier}`;
   `target_class` must be within the field's typed targets
   (FA-ASSERTION for Evidence / Derived From / Supersedes /
   Contradictions). Embedded keys are rejected as `E-REF-TYPING`.
6. **Typed-target note:** Content and external-system anchors are
   provenance-grade locators, not contracted classes (ADR-0116 D-5
   note); they are not typed targets of the Evidence field.
7. **Metadata may be empty.** `Metadata` is operational/carrying only,
   never semantic (D-2). Only exactly-one `StructuredRecord` fields
   (Authority, Behaviour) must be non-empty.
8. **Dangling references are layer-1 valid.** References identify; they
   do not resolve (ACA-10 D-4/D-5 availability discipline). The
   filesystem provider must not enforce reference existence at
   admission.

---

## Verification

```text
go run ./cmd/registergen          GENERATION: OK
go run ./cmd/registergen -verify  REGENERATION GATE: PASS (empty diff)
go build ./...                    PASS
go vet ./...                      PASS
go test ./...                     PASS (4/4 tests; 11 fixture subtests)
```

Validator acceptance report (WP-04-AC8g / AC8h):

```text
assertion-positive-full.yaml      ACCEPTED
negative-unknown-field.yaml       REJECTED  E-UNKNOWN-FIELD
negative-missing-required.yaml    REJECTED  E-MISSING-REQUIRED
negative-cardinality.yaml         REJECTED  E-CARDINALITY
negative-ref-untyped.yaml         REJECTED  E-REF-TYPING
negative-ref-wrong-type.yaml      REJECTED  E-REF-TYPING
negative-ref-embedding.yaml       REJECTED  E-REF-TYPING
negative-enum-violation.yaml      REJECTED  E-ENUM-MEMBERSHIP
negative-malformed-value.yaml     REJECTED  E-MALFORMED-VALUE
negative-yaml-profile-alias.yaml  REJECTED  E-YAML-PROFILE
negative-version-violation.yaml   REJECTED  E-VERSION
```

Negative fixtures are generated artefacts derived from the same
Canonical Contract Register as the positive fixture (mechanical
mutations of the register-derived positive object) — never hand-authored
test assets (WP-04 Negative Fixture Principle). A contract is complete
only when both valid and invalid representations can be generated
mechanically.

---

## Acceptance Criteria Verification

| AC | Result | Evidence |
|----|--------|----------|
| WP-04-AC1 Canonical Contract Register exists | PASS | `contracts/register.yaml` (revision 1, 2026-11-18) |
| WP-04-AC2 Every class F-A..F-F represented | PASS | 40 classes across 6 family files + 3 fabric classes (43 register entries; ADR-0140 D-2 40 + ADR-0142/0143 3) |
| WP-04-AC3 Owning ADR / determination / derivation per contract | PASS | per-class fields in every family file; generated crosswalk |
| WP-04-AC4 Reference typing implements IR-1..IR-8 | PASS | see IR coverage map below |
| WP-04-AC5 Enumerations implement D-6 | PASS | value-carrying closed sets ratified; open/deferred sets reference-carrying or deferred; Registry Owns Meaning |
| WP-04-AC6 Generated Go contract types exist | PASS | `latticecontracts.Assertion`, `RecordReference` |
| WP-04-AC7 Generated validators exist | PASS | `ValidateLatticeDocument` |
| WP-04-AC8 Generated fixtures exist | PASS | 11 fixtures + index |
| WP-04-AC8a Positive fixtures for every implemented class | PASS | FA-ASSERTION is the only implemented class; 1 positive fixture |
| WP-04-AC8b Negative fixtures per contracted classes | PASS | 10 negatives across all eight contracted violation classes |
| WP-04-AC8c Unknown-field violations (Y-5) | PASS | `negative-unknown-field.yaml` (uses the forbidden `Referenced By Engrams` field — INV-2 demonstrated) |
| WP-04-AC8d Closed-enumeration violations (D-6) | PASS | `negative-enum-violation.yaml` (Fact Status: Ratified) |
| WP-04-AC8e Reference-typing violations IR-1..IR-8 | PASS | three ref fixtures; see coverage map |
| WP-04-AC8f YAML-profile violations (D-7) | PASS | `negative-yaml-profile-alias.yaml` (anchor + alias) |
| WP-04-AC8g Validators reject all negative fixtures | PASS | test run above — all 10 rejected by contracted rule |
| WP-04-AC8h Validators accept all positive fixtures | PASS | test run above |
| WP-04-AC9 Generated documentation exists | PASS | FA-ASSERTION.md + manifest.md |
| WP-04-AC10 Provenance metadata on generated artefacts | PASS | header block on gen file, docs, fixture index |
| WP-04-AC11 Regeneration workflow exists | PASS | `cmd/registergen` generate + `-verify` gate |
| WP-04-AC12 Delete-and-recreate without information loss | PASS | engine, types, fixtures, index and docs are all emitted by `internal/registergen`; deleting the three generated dirs and regenerating reproduces them byte-identically (gate enforces) |
| WP-04-AC13 No hand-authored runtime contract type | PASS | zero types hand-written in `internal/contract/gen/`; everything in that package is emitted. The generator itself (`internal/registergen`) is the implementation-layer generation framework, not a contract type |
| WP-04-AC14 CC-2 production obligations demonstrably satisfied | PASS AT FOUNDATION GRADE — see honest disposition below |
| WP-04-AC15 CC-3 crosswalk inputs produced | PASS | `docs/contracts/generated/crosswalk.md` |
| WP-04-AC16 CC-4 naming/instrument-form flags tracked | PASS | CCR-STAGE-1..42 register; D2-5 instrument-form and singular/plural naming follow-ups remain flagged, not silently lapsed |
| WP-04-AC17 Repository builds after integration | PASS | `go build ./... && go vet ./...` clean |
| WP-04-AC18 No persistence provider required | PASS | no provider code written; provider-agnostic contract surface only |

## AC-14 / CC-2 Honest Disposition (surfaced to Authority)

CC-2 required Canonical Contract Register **production**, including F-F
contract production. WP-04 satisfies CC-2 at **foundation grade**:

```text
Register exists and is the practical source of implementation truth.
Full class inventory (F-A through F-F plus post-ratification fabric)
with per-class derivation mapping and crosswalk.
Field-level derivation and generation: FA-ASSERTION only.
All other classes: staged derivation with tracked staging references.
```

Field-level production for the remaining 39 staged classes is **not**
claimed and remains owed to register production (ADR-0140 D2-2), gated
by the TA-01 D-7 exclusions and standing pauses. This disposition is
surfaced to the Authority rather than silently absorbed. The staged
register is enumerated in the generated crosswalk.

---

## IR-1..IR-8 Coverage Map (AC-8e)

```text
IR-1  identity/single canonical reference      enforced: exactly-one Id;
                                               reference shape {target_class,
                                               identifier} — negative:
                                               cardinality + missing-required
IR-2  reference discipline over embedding      enforced: IR-3 rejection
IR-3  references never embed                   enforced: extra keys in a
                                               reference mapping → E-REF-TYPING
                                               — negative: ref-embedding
IR-4  target typing                            enforced: target_class must be
                                               in the field's typed targets —
                                               negatives: ref-untyped,
                                               ref-wrong-type
IR-5  resolution vs identity separation        enforced by engine design:
                                               dangling identifiers valid at
                                               layer 1 (availability, not
                                               authority — ACA-10 D-4)
IR-6  reference-carriage stability             discipline recorded: only the
                                               two canonical keys are accepted;
                                               validator rejects all others
IR-7  no transitive embedding through chains   partially enforced: alias node
                                               rejection removes YAML-level
                                               indirection (E-YAML-PROFILE);
                                               chain semantics are an
                                               implementation surface (WP-05+)
IR-8  reference metadata discipline            discipline recorded: no reference
                                               metadata keys are contracted;
                                               any addition requires owning-
                                               record amendment first
```

---

## Deviations and Notes (recorded, not silent)

1. **No wall-clock timestamp in generated artefacts.** WP-02 §4.2
   specified a `generated-at` provenance field. WP-04 emits register
   revision + revised date instead: generation is byte-deterministic so
   the regeneration gate can diff empty. Recorded as a
   determinism-over-timestamp decision; the WP-02 report itself remains
   unamended.
2. **Generator CLI placement.** The WP-04 directive sketched a single
   `internal/registergen` binary; the implementation places the
   generation framework in `internal/registergen` (library, importable
   by tests) and the CLI in `cmd/registergen`. Behaviour identical;
   noted for the record.
3. **Dangling references valid at layer 1.** Deliberate: resolution is
   an availability discipline (ACA-10 D-4); admission validation does
   not enforce reference existence. WP-05 must preserve this separation.
4. **Fabric classes in the lattice Register.** FF-A/B/C are recorded for
   inventory completeness (CC-2) with generation deferred; FF-A has no
   stored record class and is marked `field_derivation: not-applicable`.
5. **Dependency.** `gopkg.in/yaml.v3 v3.0.1` is the only dependency, used
   by the generator and the generated validator (YAML posture enforcement
   is implementation-layer tooling; YAML/JSON Schema remain derivation
   targets only per WP-02 — AB-06).

---

## Success Criteria

```text
SC-1  Register is the practical source of implementation truth        MET
SC-2  All generated artefacts derive exclusively from the Register    MET
SC-3  Manual contract drift is mechanically detectable                MET (gate + CI test)
SC-4  WP-05 can consume generated types without contract
      reinterpretation                                                MET (handoff package)
SC-5  WP-07/WP-08 can consume generated validators and fixtures
      without additional contract work                                MET (index-driven tests)
```

---

## Completion Criteria

```text
Canonical Contract Register exists ............ YES
Generated artefacts exist ..................... YES
Positive fixtures created ..................... YES
Negative fixtures created ..................... YES
Validators accept positive fixtures ........... YES
Validators reject negative fixtures ........... YES
Provenance exists ............................. YES
Regeneration gate exists ...................... YES
Build succeeds ................................ YES
WP-05 inputs exist ............................ YES
```

"Generated artefacts may be deleted and recreated solely from the
Canonical Contract Register without loss of contract information" —
TRUE (AC-12; all surfaces emitted by the generator, gate-verified).

## Closure

```text
WP-04 CLOSED.

WP-05 (Filesystem Persistence Provider) is READY and unblocked.
```

Registry impact: NONE (R-2) — Tranche A execution record.

## End Of WP-04 Execution Record
