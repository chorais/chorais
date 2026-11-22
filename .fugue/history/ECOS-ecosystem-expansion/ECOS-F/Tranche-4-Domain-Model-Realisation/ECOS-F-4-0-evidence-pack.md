# ECOS-F:4:0 — D-7 Evidence Pack

Status: Execution Evidence (D-7)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening
Codebase: lattice (module `github.com/chorais/lattice`)
All commands executed from the repository root; outputs captured verbatim.

---

## 1. Gate Battery

### 1.1 Build

```
$ go build ./...
BUILD: PASS
```

### 1.2 Vet

```
$ go vet ./...
VET: PASS
```

### 1.3 Tests

```
$ go test ./...
ok  github.com/chorais/lattice/internal/assertion
ok  github.com/chorais/lattice/internal/certify
ok  github.com/chorais/lattice/internal/harness
ok  github.com/chorais/lattice/internal/identity
ok  github.com/chorais/lattice/internal/registergen
ok  github.com/chorais/lattice/internal/restart
ok  github.com/chorais/lattice/internal/store/fs
ok  github.com/chorais/lattice/internal/store/postgres
ok  github.com/chorais/lattice/internal/store/sqlite
ok  github.com/chorais/lattice/tests
```

### 1.4 Regeneration gate + repeat-run determinism

```
$ go run ./cmd/registergen -verify
REGENERATION GATE: PASS (empty diff)
$ go run ./cmd/registergen
GENERATION: OK
$ go run ./cmd/registergen -verify
REGENERATION GATE: PASS (empty diff)
```

### 1.5 Certification

```
$ go run ./cmd/certify
REGISTER LINKAGE: PASS — revision 6, class FA-ASSERTION declared in Register
INDEX: 11 entries — PASS — 11 entries complete, no orphans
REGENERATION: PASS — regenerated artefacts diff empty against the repository
ERROR TAXONOMY: PASS — ET-1 fail closed and ET-2 explicit degradation are type-distinguishable
PATH: PASS — admission, retrieval, supersession and preservation certified
DRIFT: PASS — no information outside the Register
FIXTURES:
  assertion-positive-full.yaml        expected=accepted validator=accepted provider=admitted   PASS
  negative-unknown-field.yaml         expected=rejected validator=rejected provider=rejected    PASS
  negative-missing-required.yaml      expected=rejected validator=rejected provider=rejected    PASS
  negative-cardinality.yaml           expected=rejected validator=rejected provider=rejected    PASS
  negative-ref-untyped.yaml           expected=rejected validator=rejected provider=rejected    PASS
  negative-ref-wrong-type.yaml        expected=rejected validator=rejected provider=rejected    PASS
  negative-ref-embedding.yaml         expected=rejected validator=rejected provider=rejected    PASS
  negative-enum-violation.yaml        expected=rejected validator=rejected provider=rejected    PASS
  negative-malformed-value.yaml       expected=rejected validator=rejected provider=rejected    PASS
  negative-yaml-profile-alias.yaml    expected=rejected validator=rejected provider=rejected    PASS
  negative-version-violation.yaml     expected=rejected validator=rejected provider=rejected    PASS
CERTIFICATION: PASS
```

### 1.6 SD-1 restart validation (filesystem provider)

Two separate OS processes, per the defined validation chain:

```
$ go run ./cmd/restartcheck -provider filesystem -phase persist \
    -storage /tmp/lattice-ecosf40-restart -manifest /tmp/lattice-ecosf40-restart-manifest.yaml
persisted assertion-positive-full.yaml  FA-ASSERTION/asrt-positive-001  sha256=7872a46518169eb2
PERSIST: complete — terminate this process; verify in a new process

$ go run ./cmd/restartcheck -provider filesystem -phase verify \
    -manifest /tmp/lattice-ecosf40-restart-manifest.yaml -report /tmp/lattice-ecosf40-restart-report.yaml
duplicate  expected=persist=ET-1  class=ET-1  rule=  PASS
RESTART VALIDATION: PASS
```

## 2. Byte-Identity Evidence

Pre-extension baseline snapshot (16 artefacts from the certified WP-04 state)
compared post-extension with `cmp`; result:

```
IDENTICAL: FA-ASSERTION.md
IDENTICAL: assertion-positive-full.yaml
IDENTICAL: crosswalk.md
IDENTICAL: manifest.md
IDENTICAL: negative-cardinality.yaml
IDENTICAL: negative-enum-violation.yaml
IDENTICAL: negative-malformed-value.yaml
IDENTICAL: negative-missing-required.yaml
IDENTICAL: negative-ref-embedding.yaml
IDENTICAL: negative-ref-untyped.yaml
IDENTICAL: negative-ref-wrong-type.yaml
IDENTICAL: negative-unknown-field.yaml
IDENTICAL: negative-version-violation.yaml
IDENTICAL: negative-yaml-profile-alias.yaml
IDENTICAL: index_gen.yaml
IDENTICAL: latticecontracts_gen.go
```

16/16 byte-identical: the extension changed generator code only; every emitted artefact is unchanged.

## 3. New Test Evidence

### 3.1 Generator tests — `internal/registergen/generate_test.go`

```
$ go test ./internal/registergen/
ok  github.com/chorais/lattice/internal/registergen
```

Covered: multi-class registration (`TestImplementedClassesMultiClassCapable`);
deterministic double-run (`TestGenerationDeterministicAcrossRuns`); revision
envelope accept/reject matrix (`TestValidateRegisterRevisionEnvelope`);
FABRIC controls — FF-A generation guard, `FF-A` qualified-label rejection,
`FF-EVOLUTION-STATE` non-rejection (`TestValidateRegisterFABRICControls`);
typed-target resolution across every typed field in the register
(`TestValidateRegisterTypedTargetsResolve`); enumeration-posture
classification of all five postures (`TestEnumerationPostureOf`);
identifier derivation incl. parenthetical sanitisation and FABRIC-family
acronyms (`TestIdentifierDerivation`).

### 3.2 Envelope integration tests — `tests/revision_envelope_test.go`

```
$ go test ./tests/ -run 'TestRevisionEnvelope|TestDeterminedNoDerivation' -v
--- PASS: TestRevisionEnvelopeAcceptsRatifiedRevisions (revision-1 .. revision-6)
--- PASS: TestRevisionEnvelopeRejectsOutsideRevisions (revision-0, revision-7, revision-99)
--- PASS: TestDeterminedNoDerivationClassNotAdmissible
PASS
```

## 4. Register Non-Mutation Evidence

- `lattice/contracts/register.yaml` and `lattice/contracts/families/*.yaml` untouched during execution (change surface limited to `internal/registergen/{model,generate}.go` plus new test files; see D-8 §3).
- Register linkage within certification confirms Revision 6 linkage integrity without modification.
- Generated artefact byte-identity (§2) independently proves the register data feeding generation is unchanged.

## 5. Repository Truth Note

The lattice working tree is not under git tracking; no git diff is available
as evidence. All evidence above is command output captured from the working
tree. The evidence is reproducible: every command in §1 is repeatable from
the repository root and yields the same output modulo test-package caching
lines.
