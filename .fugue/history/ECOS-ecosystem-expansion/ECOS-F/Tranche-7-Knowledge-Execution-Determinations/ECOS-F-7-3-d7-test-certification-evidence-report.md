# ECOS-F:7:3
# D-7 Test & Certification Evidence Report (S-6/S-7)

## Status

Deliverable of ECOS-F:7:3 (Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act).
This report indexes the test estate and the CP-4 evidence produced,
and records the fresh verification battery.

## Test Estate

```text
internal/evolution/foundation_test.go      32 tests (in-package,
                                           filesystem provider):
                                           positive paths (assertion +
                                           relationship), FD record
                                           verification, governance
                                           linkage (1- and 2-record),
                                           denial postures
                                           (candidate/subject/evidence
                                           not realised, visibility
                                           denied — content-free,
                                           nothing persisted),
                                           change-type gate,
                                           status-field mismatch,
                                           evidence-subject mismatch,
                                           subject-class gate,
                                           store-admission evidence-class
                                           rejection, trigger enum gate,
                                           candidate-class gate,
                                           closed-key/duplicate-key/
                                           malformed/missing-trigger/
                                           unsafe-component ET-1s,
                                           determinism (byte-identical
                                           outcomes in fresh stores),
                                           re-execution identity
                                           collision, trust None/Strong/
                                           tri-phase/divergence,
                                           zero-grant-path
internal/evolution/provider_test.go        2 black-box tests, three
                                           providers (filesystem, sqlite,
                                           postgres — PostgreSQL legs ran
                                           and passed, not skipped):
                                           byte-identical outcome
                                           payloads incl. gate
                                           classifications; persisted FD
                                           record byte-identical across
                                           providers
internal/restart/foundation_restart_test.go
                                           4 tests: in-process chain on
                                           three providers (postgres
                                           runs, not skipped) with
                                           deterministic linkage
                                           assertions, plus the
                                           comparison-surface agreement
                                           test
```

## Live Invocation Evidence

`lattice foundation` was executed against a live sqlite store through
the production CLI (dispatch in `cmd/lattice/main.go`): the smoke
request consumed candidate `ff-evolution-candidate-det-001`, resolved
subject `FA-ASSERTION/asrt-det-001`, produced the full governance
outcome (provenance block, transition observation, linkage of 2
governance records with recorded decisions, integrated assessment
evidence) and persisted the FD trigger-event record with round-trip
verification. The invocation surface is production-reachable, not
test-only.

## CP-4 Evidence Produced (S-7 — preparation, not execution)

CP-4 remains a separately commissioned certification stage. The
following reusable evidence was produced toward it:

```text
CP4-C1 (knowledge execution realised)      the foundation surface
                                           exists, executes and is
                                           invocation-reachable; this
                                           report and D-1
CP4-C2 (determination correctness)         candidate consumption gates,
                                           linkage correctness and FD
                                           record correctness verified
                                           across the test estate
                                           (D-1..D-4)
CP4-C3 (trust consumption certified)       trust no-cache evidence on
                                           the foundation surface
                                           (D-5 DV-2), extending the
                                           certified :7:1/:7:2 posture
CP4-C4 (governance-boundary verification)  zero-grant-path,
                                           schema-≠-governance and
                                           engines-propose evidence
                                           (D-5 DV-1/DV-4/DV-5)
CP4-C6 (provider and restart certification)  provider equivalence tests
                                           plus the 11-phase SD-1 chain
                                           on three providers with
                                           three-way equivalence (D-6)
CP4-C5 / CP4-C7 / CP4-C8                   remain future commissioned
                                           work (floor revalidation,
                                           evolution-candidate
                                           certification, repository
                                           truth inspection)
```

No certification execution occurred; CP-1, CP-2 and CP-3 remain
preserved certification floors (fresh battery below).

## Fresh Verification Battery (all green, final code state)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                21 packages ok (32 foundation
                                      tests + 2 provider tests + 4
                                      foundation restart tests new
                                      this work unit; PostgreSQL
                                      legs ran and passed, not
                                      skipped)
go run ./cmd/registergen -verify      PASS — empty diff
go run ./cmd/behaviourgen -verify     PASS — empty diff, 0 orphans
```

## SD-1 Chain Evidence (fresh, OS-process)

```text
11-phase chain (persist → enumerate-verify → discovery-persist →
discovery-verify → determination-persist → determination-verify →
foundation-persist → foundation-verify → query-persist →
query-verify → verify) exit 0 on filesystem, sqlite and postgres;
foundation-verify 2/2 executions all-verdict-PASS and FD 5/5 per
provider; three-way foundation-compare PASS (all pairs AGREE).
```

## Conclusion

The test estate covers every commissioned behaviour path, gate and
doctrine with executable evidence; the fresh battery is green on the
final code state; CP-4 preparation evidence is banked without
executing certification. S-6/S-7 are satisfied.
