# ECOS-F Tranche A — WP-05 Execution Record
# Filesystem Persistence Provider

## Status

EXECUTED — COMPLETE

## Authority Basis

Authorised by:

```text
TA-01 D-6 — WP-05
TA-04 D-5 — WP-05 Commencement
```

Directive transcribed verbatim:

```text
WP-05-filesystem-persistence-provider-execution-directive.md
```

Execution location: `~/dev/lattice` (module `github.com/chorais/lattice`).

---

## Purpose (Restated)

Prove that the generated contract foundation produced by WP-04 can be
persisted, retrieved, validated and recovered without contract
reinterpretation and without provider-specific contract variants:

```text
Contract → Persistence → Retrieval → Validation
```

---

## Implementation Summary

| Component | Location (lattice repo) | Notes |
|-----------|--------------------------|-------|
| Provider pattern + error classification | `internal/store/` (`store.go`, `envelope.go`) | `store.Store` interface, `RecordRef`, `Capabilities` (IA-01 §14), `Error` with ET-1/ET-2 classes, envelope + IR-1 identity extraction |
| Filesystem provider | `internal/store/fs/fs.go` | raw path `Persist([]byte)`, typed path `PersistAssertion(gen.Assertion, revision)`, `Retrieve`, `Exists`, atomic writes |
| Provider tests (fixture execution) | `internal/store/fs/fs_test.go` | full generated fixture corpus executed against the provider (A-9/A-10) |
| Provider documentation | `docs/providers/filesystem.md` | D-2 layout, D-3/D-4 APIs, D-5 validation model, D-6 ET mapping, D-9 limitations |
| WP-06 handoff | `docs/WP-06-HANDOFF.md` | D-10 |

### Design decisions (binding downstream)

1. **One validation authority.** Admission and retrieval both validate
   exclusively through the generated layer-1 validator
   (`gen.ValidateLatticeDocument`). The provider adds no semantic rules
   (AC-2, AC-19; ADR-0140 D-5; IA-01 §5.2 silent adaptation prohibited).
2. **Raw path is class-agnostic.** `Persist` accepts any contract-envelope
   document; the class comes from the document `type` field. Typed
   `PersistAssertion` renders the generated value and routes through the
   same validated raw path — one admission gate.
3. **Persisted document = authoritative record.** The exact validated bytes
   are stored (inline storage class, IA-01 §6.2) and returned byte-identical
   on retrieval (determinism, SC-4).
4. **ET-2 absence, never success-shaped.** Missing records return
   `(nil, ET-2 error)` — type-distinguishable degradation per ACA-10 D-5
   (AC-10).
5. **Corrupt stored records fail closed.** A stored document that no longer
   validates is never returned; retrieval validation failure is ET-1
   (AC-5, AC-9).
6. **Duplicate identity fails closed.** No silent overwrite (IA-01 §9.3);
   no update/delete API exists in WP-05.
7. **Capabilities declared honestly** (IA-01 §14): transactions, snapshots,
   replication, sharding, externalised storage, optimistic concurrency all
   declared false; single-record atomic create via temp-file + rename
   (IA-01 §10.1).
8. **Typed-path normalisation is rendering only:** nil maps/slices render as
   empty containers ("present at admission, may be empty", ADR-0116 D-3);
   no content is injected or adapted.

---

## Verification (D-7/D-8 fixture execution results)

```text
go build ./...   PASS
go vet ./...     PASS
go test ./...    PASS
go run ./cmd/registergen -verify   REGENERATION GATE: PASS (empty diff)  → AC-18
```

Positive fixture execution (A-9):

```text
assertion-positive-full.yaml
  admitted                 PASS
  reference matches identity (FA-ASSERTION / Id)   PASS
  exists after persist     PASS
  byte-identical retrieval PASS
  retrieval validation     PASS
  typed persist/retrieve/decode round trip equal   PASS
```

Negative fixture execution (A-10) — every fixture is rejected **ET-1 with
its contracted rule**; nothing is admitted (AC-6, AC-7, AC-9, AC-11..AC-14):

```text
negative-unknown-field.yaml       REJECTED  E-UNKNOWN-FIELD   (AC-11)
negative-missing-required.yaml    REJECTED  E-MISSING-REQUIRED
negative-cardinality.yaml         REJECTED  E-CARDINALITY
negative-ref-untyped.yaml         REJECTED  E-REF-TYPING      (AC-13)
negative-ref-wrong-type.yaml      REJECTED  E-REF-TYPING      (AC-13)
negative-ref-embedding.yaml       REJECTED  E-REF-TYPING      (AC-13)
negative-enum-violation.yaml      REJECTED  E-ENUM-MEMBERSHIP (AC-12)
negative-malformed-value.yaml     REJECTED  E-MALFORMED-VALUE
negative-yaml-profile-alias.yaml  REJECTED  E-YAML-PROFILE    (AC-14)
negative-version-violation.yaml   REJECTED  E-VERSION
```

Additional provider behaviour tests:

```text
retrieve absent record      → (nil, ET-2)          AC-10
duplicate persist           → ET-1, store unchanged
corrupt stored record       → ET-1 E-UNKNOWN-FIELD, never returned
unsafe record references    → ET-1 (path-traversal guard)
capabilities                → all unimplemented capabilities declared false
```

---

## Acceptance Criteria Verification

| AC | Result | Evidence |
|----|--------|----------|
| WP-05-AC1 Filesystem provider exists | PASS | `internal/store/fs` |
| WP-05-AC2 Consumes generated artefacts without modification | PASS | validation via `gen.ValidateLatticeDocument` only; zero generated-file changes (gate empty) |
| WP-05-AC3 Valid assertions persisted | PASS | raw + typed path tests |
| WP-05-AC4 Persisted records retrieved | PASS | byte-identical round trip |
| WP-05-AC5 Retrieved records validate | PASS | retrieval re-validation |
| WP-05-AC6 Invalid records rejected | PASS | negative fixture execution |
| WP-05-AC7 No negative fixture admitted | PASS | all 10 rejected |
| WP-05-AC8 Positive fixture admitted | PASS | 1/1 |
| WP-05-AC9 ET-1 fail closed compliance | PASS | all rejections ET-1; corrupt records never returned |
| WP-05-AC10 No ET-2 success-shaped result | PASS | absence returns nil payload + typed error |
| WP-05-AC11 Unknown fields rejected | PASS | `negative-unknown-field.yaml` (incl. forbidden Referenced-By-Engrams) |
| WP-05-AC12 Enumeration violations rejected | PASS | `negative-enum-violation.yaml` |
| WP-05-AC13 Reference-typing violations rejected | PASS | untyped / wrong-type / embedding fixtures |
| WP-05-AC14 YAML-profile violations rejected | PASS | anchor+alias fixture |
| WP-05-AC15 Build succeeds | PASS | |
| WP-05-AC16 Vet succeeds | PASS | |
| WP-05-AC17 Tests succeed | PASS | 10 provider tests + contract suite |
| WP-05-AC18 WP-04 artefacts unchanged | PASS | regeneration gate empty diff |
| WP-05-AC19 No provider-specific contract variant | PASS | provider adds no validation rules; class-agnostic raw path |
| WP-05-AC20 WP-06 proceeds without revisiting provider decisions | PASS | handoff package; IA-01-consistent surface |

---

## Success Criteria

```text
SC-1 Filesystem storage functions correctly                     MET
SC-2 Contract validation gates admission                        MET
SC-3 Persistence is contract-driven                             MET (class-agnostic, validator-only)
SC-4 Provider behaviour is deterministic                        MET (byte-identical round trip)
SC-5 Generated fixtures execute successfully against provider   MET (11/11)
SC-6 Contract → Persistence → Retrieval → Validation proven     MET
```

Completion statement — "A generated Assertion may be validated, persisted,
retrieved, revalidated and returned without loss of contract integrity":

```text
TRUE — demonstrated raw (byte-identical) and typed (DeepEqual) paths.
```

---

## Known Limitations & Deferred Items (surfaced, owned, not lapsed)

1. **ULID admission not gated at WP-05.** IA-01 §2.2 mandates ULID record
   identifiers; the provider accepts any contract-valid `Id`. Enforcing
   identifier format at the provider would constitute a provider-side
   contract extension (AC-19 prohibits provider-specific contract variants).
   ULID admission policy is surfaced as a **WP-06 decision surface**.
2. **IA-01 Record Envelope (§4.1) deferred.** RecordVersion, LifecycleState,
   StorageClass, CreatedAt/LastModifiedAt are not persisted in WP-05; the
   contracted scope (directive A-7) is the WP-04 contract envelope. WP-06
   may require RecordVersion if update semantics are introduced. Identity
   stability (IA-01 §2.1/§2.3) is already honoured.
3. **No index, ordering or pagination** (IA-01 §8, §12): directory-per-class
   listing only; indexes remain derived artefacts.
4. **No update/delete operations**: create/read only in WP-05 scope.
5. **Single node**: no sharding, replication, snapshots, backup, restore,
   compression, encryption — declared false, never implied.

Items 1–5 are recorded in `docs/providers/filesystem.md` §7 and the WP-06
handoff; none blocks WP-06.

---

## Deliverables Checklist

| Deliverable | Required | Produced |
|------------|----------|----------|
| Filesystem Provider | ☐ | ☑ `internal/store/fs` |
| Filesystem Layout Spec | ☐ | ☑ `docs/providers/filesystem.md` §1 |
| Persistence API | ☐ | ☑ `store.Store` / `fs.Provider` |
| Retrieval API | ☐ | ☑ `Retrieve` / `Exists` |
| Validation Integration | ☐ | ☑ generated validator at admission + retrieval |
| ET-1 / ET-2 Implementation | ☐ | ☑ `internal/store` classification |
| Positive Fixture Results | ☐ | ☑ admitted + round trip |
| Negative Fixture Results | ☐ | ☑ 10/10 rejected by contracted rule |
| Provider Documentation | ☐ | ☑ `docs/providers/filesystem.md` |
| Build Verification | ☐ | ☑ |
| Vet Verification | ☐ | ☑ |
| Test Verification | ☐ | ☑ |
| WP-06 Handoff Package | ☐ | ☑ `docs/WP-06-HANDOFF.md` |

---

## Completion Criteria

```text
Filesystem Provider Exists ................. YES
Assertions Can Be Persisted ................ YES
Assertions Can Be Retrieved ................ YES
Positive Fixtures Pass ..................... YES
Negative Fixtures Fail ..................... YES
Build Passes ............................... YES
Vet Passes ................................. YES
Tests Pass ................................. YES
```

## Closure

```text
WP-05 CLOSED.

WP-06 (Assertion Persistence Path) is READY and unblocked (O-6).
WP-08 (First End-To-End Path) input path established (O-6).
```

Registry impact: NONE (R-2) — Tranche A execution record.

## End Of WP-05 Execution Record
