# ECOS-F Tranche A
# WP-07 Execution Record
# Contract Validation Certification

## Status

EXECUTED — CLOSED. ACCEPTED as COMPLETE by TA-07 (WP-07 Authority
Disposition & WP-08 Readiness Determination): contract certification
established, drift assessment accepted (no drift identified), WP-08
assessed READY — NOT authorised. Active delivery work PAUSED; programme
in AWAITING AUTHORITY DIRECTION state (TA-07 D-6..D-8).

## Authority Basis

Executed under:

```text
TA-06 D-5
WP-07 Commencement
```

with the scope constraint of:

```text
TA-06 D-6
```

and the success condition of:

```text
TA-06 D-7
```

---

# Inputs Consumed

```text
WP-04 Contract Foundation (Canonical Contract Register, generated types,
                      validators, fixtures, regeneration gate)
WP-05 Filesystem Provider (internal/store, internal/store/fs)
WP-06 Assertion Persistence Path (internal/assertion, internal/identity)
Canonical Contract Register (contracts/register.yaml, contracts/families)
Generated fixture corpus + index (tests/fixtures/generated)
```

---

# Implementation Surface

## internal/certify (new)

The certification harness — the first formal, mechanical
contract-conformance capability for Lattice (TA-06 D-5..D-7). One
certification matrix executes against the repository corpus and reports,
per surface:

```text
register linkage    fixture revision + contract class resolve against the
                    Register itself
index certification index complete, no orphan fixtures, expectations and
                    rules contracted
validator surface   generated validator accepts every positive fixture and
                    rejects every negative fixture by its contracted rule
provider surface    filesystem provider verdict equals validator verdict;
                    negative rejection is ET-1 with the same rule
path surface        assertion path admits, retrieves, supersedes with
                    contract preservation of every produced document
regeneration        WP-02 §4 regeneration gate diff empty (WP-07 A-6)
error taxonomy      ET-1 fail closed vs ET-2 explicit degradation
                    type-distinguishable across absent, invalid, duplicate
                    and corrupt probes (WP-07 A-5)
drift               no information outside the Register: regeneration
                    empty + provider rule == validator rule across the
                    corpus + index rules contracted (WP-07 A-9)
```

The harness consumes generated artefacts exclusively (WP-04 Negative
Fixture Principle). Its negative-control data exists only in harness
memory and temporary directories — never in the contract corpus.

Certification scratch stores are non-authoritative and are provisioned
as temporary directories, removed after execution (IA-01 §12.1).

## cmd/certify (new)

Certification CLI:

```text
go run ./cmd/certify           execute the matrix against the repository corpus
go run ./cmd/certify -report <path>
                               ... and write the machine-readable report (D-1)
```

Exit 0 certification pass; exit 1 certification fail; exit 2 harness
execution error. Verdicts — including failures — are carried in the
Report; only corpus/harness faults abort execution.

## docs/certification/wp-07-certification-report.yaml (new)

The committed machine-readable certification report (D-1): register
revision, register classes, index entries, per-fixture
expected/validator/provider verdicts and rules, and per-surface checks.

## internal/certify/certify_test.go (new)

Breach-detection certification — the harness is itself certified:

```text
TestCertificationMatrixPasses            full matrix against the real corpus
TestCertificationDetectsValidatorBreach  doctored positive fixture copy
                                         (unknown field) → report fails,
                                         validator rule E-UNKNOWN-FIELD
TestCertificationDetectsOrphanFixture    unlisted fixture copy → index
                                         check fails (orphan detected)
```

---

# Execution Results

The certification matrix against the real repository corpus:

```text
REGISTER LINKAGE  PASS  revision 1, class FA-ASSERTION declared in Register
INDEX             PASS  11 entries complete, no orphans
REGENERATION      PASS  regenerated artefacts diff empty
ERROR TAXONOMY    PASS  ET-1 / ET-2 type-distinguishable across all probes
PATH              PASS  admission, retrieval, supersession, preservation
DRIFT             PASS  no information outside the Register
FIXTURES          PASS  11/11 (1 positive admitted + round trip;
                        10 negatives rejected by contracted rule)
CERTIFICATION     PASS
```

Per-fixture verdicts (expected rule == validator rule == provider rule
for every negative):

```text
assertion-positive-full.yaml      accepted   admitted
negative-unknown-field.yaml       E-UNKNOWN-FIELD
negative-missing-required.yaml    E-MISSING-REQUIRED
negative-cardinality.yaml         E-CARDINALITY
negative-ref-untyped.yaml         E-REF-TYPING
negative-ref-wrong-type.yaml      E-REF-TYPING
negative-ref-embedding.yaml       E-REF-TYPING
negative-enum-violation.yaml      E-ENUM-MEMBERSHIP
negative-malformed-value.yaml     E-MALFORMED-VALUE
negative-yaml-profile-alias.yaml  E-YAML-PROFILE
negative-version-violation.yaml   E-VERSION
```

Error taxonomy probes (scratch store):

```text
absent retrieve       ET-2 only, nil payload — never success-shaped
invalid persist       ET-1 only (doctored fixture copy, memory only)
duplicate persist     ET-1 only — existing record immutable
corrupt stored record ET-1 only on retrieval — never returned
```

Repository verification:

```text
go build ./...        PASS
go vet ./...          PASS
go test ./...         PASS (certify, assertion, identity, fs, tests)
regeneration gate     PASS (empty diff — WP-04 artefacts unchanged)
```

No new external dependency was introduced (`gopkg.in/yaml.v3` already in
use). `go.mod` unchanged.

---

# Acceptance Criteria Mapping

| AC | Requirement | Evidence | Verdict |
|----|-------------|----------|---------|
| AC1 | Register sole contract authority | RegisterLinkage + RegenerationCheck | PASS |
| AC2 | Artefacts derivable solely from Register | RegenerationCheck empty diff | PASS |
| AC3 | Positive fixtures validate | fixture matrix (validator accepted) | PASS |
| AC4 | Positive fixtures persist | fixture matrix (provider admitted) | PASS |
| AC5 | Positive fixtures retrieve | byte-identical round trip | PASS |
| AC6 | Negative fixtures fail validation | fixture matrix (all rejected) | PASS |
| AC7 | Each fails for expected rule | expected_rule == validator rule, 10/10 | PASS |
| AC8 | Unknown-field detected | E-UNKNOWN-FIELD | PASS |
| AC9 | Enumeration detected | E-ENUM-MEMBERSHIP | PASS |
| AC10 | Reference violations detected | E-REF-TYPING (untyped, wrong-type, embedding) | PASS |
| AC11 | YAML-profile detected | E-YAML-PROFILE (alias) | PASS |
| AC12 | Version violations detected | E-VERSION | PASS |
| AC13 | ET-1 fails closed | taxonomy probes (invalid/duplicate/corrupt) | PASS |
| AC14 | ET-2 explicitly identifiable | absent-retrieve probe, nil payload | PASS |
| AC15 | Regeneration produces empty diff | RegenerationCheck | PASS |
| AC16 | No generated artefact needs manual correction | regeneration gate + DriftCheck | PASS |
| AC17 | Contract preservation through persistence + retrieval | PathCertification revalidation | PASS |
| AC18 | Identity validation enforced | PathCertification (WP-06 path policy retained) | PASS |
| AC19 | Supersession enforced | PathCertification (successor linked, prior preserved) | PASS |
| AC20 | No contract drift | DriftCheck (regen empty, verdicts agree, rules contracted) | PASS |
| AC21 | Build succeeds | go build ./... | PASS |
| AC22 | Vet succeeds | go vet ./... | PASS |
| AC23 | Tests succeed | go test ./... | PASS |
| AC24 | WP-08 proceeds without revisiting prior decisions | WP-08 Readiness Assessment below | CONFIRMED |

---

# Deliverables

```text
D-1   Contract Validation Certification Report
      docs/certification/wp-07-certification-report.yaml + cmd/certify
D-2   Positive Fixture Certification        fixture matrix (accepted/admitted)
D-3   Negative Fixture Certification        fixture matrix (rejected, by rule)
D-4   Validator Certification               validator surface verdicts
D-5   Error Taxonomy Certification          ErrorTaxonomy check (4 probes)
D-6   Regeneration Certification            RegenerationCheck (empty diff)
D-7   Persistence Conformance               provider surface + round trips
D-8   Assertion Path Conformance            PathCertification
D-9   Contract Drift Assessment             DriftCheck — see below
D-10  WP-08 Readiness Assessment            see below
```

---

# D-9 Contract Drift Assessment

```text
No drift identified.

The regeneration gate holds: every generated artefact is byte-identical
to a regeneration from the Canonical Contract Register, and no
unexpected file exists in any generated directory.

The provider introduces no rule semantics of its own: for every fixture,
the provider verdict equals the validator verdict and, for rejections,
the provider rule equals the validator rule — one validation authority.

The index expectations are contracted rules exclusively; no fixture
carries an expectation the validator taxonomy does not declare.

The harness asserts conformance mechanically; it adds no contract
information and owns none.
```

---

# WP-08 Readiness Assessment (D-10)

```text
WP-08 (First End-To-End Milestone) may proceed without revisiting:

  Contract Foundation   certified — AC1..AC2, regeneration gate
  Filesystem Provider   certified — persistence + retrieval conformance
  Assertion Lifecycle   certified — identity, supersession, preservation

The TA-01 D-8 milestone chain

  Contract → Generated Type → Filesystem Provider → Persist Assertion →
  Retrieve Assertion → Contract Validation → Integration Test Success

is now demonstrated surface-by-surface under certification. WP-08
remains to execute the chain as an integration milestone, without new
contract, persistence or validation work.
```

---

# Limitations Surfaced (owned, not lapsed)

```text
Certification scope — the matrix certifies implemented contract classes
(FA-ASSERTION surface); classes declared in the Register but not yet
implemented carry no fixture corpus and are not exercised. This is the
WP-04 staged-derivation position, unchanged.

Certification stores are scratch — certification never writes to an
authoritative store; results are evidence, not records (IA-01 §12.1).

Breach detection coverage — harness breach tests cover validator breach
(doctored document) and index breach (orphan fixture); provider-breach
simulation is covered indirectly through the provider==validator
verdict-agreement requirement.
```

---

# WP-07 Disposition Requested

WP-07 is submitted for Authority disposition as:

```text
COMPLETE
```

with readiness for:

```text
WP-08
First End-To-End Milestone
```

## End Of WP-07 Execution Record
