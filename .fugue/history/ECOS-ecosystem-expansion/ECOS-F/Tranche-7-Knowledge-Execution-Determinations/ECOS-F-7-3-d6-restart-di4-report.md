# ECOS-F:7:3
# D-6 Restart & DI-4 Report (S-5 SD-1 Extension; IO-4)

## Status

Deliverable of ECOS-F:7:3 (Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act).
This report records (a) the SD-1 restart-chain extension for the
foundation surface and its fresh three-provider execution, and (b) the
DI-4 trigger analysis and disposition.

## Part A — SD-1 Foundation Restart Chain

### New Chain Phases

The certified restart chain was extended additively (no existing
phase, type or report modified) with:

```text
internal/restart/foundation.go           FoundationPersistPhase /
                                         FoundationVerifyPhase /
                                         CompareFoundationReports;
                                         inline canonical request specs;
                                         manifest, report and cross-report
                                         types
internal/restart/foundation_restart_test.go
                                         in-process chain tests
                                         (filesystem, sqlite, postgres;
                                         postgres runs, not skipped)
cmd/restartcheck/main.go                 -fmanifest flag;
                                         foundation-persist / -verify /
                                         -compare phase wiring;
                                         chain-order documentation
                                         updated additively
```

### Chain Semantics

The foundation chain follows the determination chain's proven
pattern, with one deliberate difference: **foundation-persist seeds
nothing**. The foundation population is the determination
population — the subject, evidence, candidate and governance records
were seeded by determination-persist, and re-seeding them would
collide fail-closed at the record identity. foundation-persist
therefore must follow determination-verify.

foundation-verify is population-mutating (it persists reproduction
trigger-event records) and never disposes postgres, so the full
certified chain order becomes:

```text
persist → enumerate-verify → discovery-persist → discovery-verify →
determination-persist → determination-verify → foundation-persist →
foundation-verify → query-persist → query-verify → verify
```

### Per-Execution Verification (foundation-verify)

For each canonical execution:

```text
(a) SD-1 persistence      the FD trigger-event record survives the
                          restart byte-identical and layer-1 valid
                          (exists / retrieve / SHA-256 match /
                          contract-valid)
(b) identity collision    re-executing the canonical request after
                          restart collides fail-closed at the record
                          identity (ET-1); the record is never
                          overwritten
(c) reproduction          a fresh request (distinct identity, same
                          candidate and trigger) reproduces the
                          recorded outcome deterministically:
                          trigger, subject, evidence, status
                          transition, governance linkage, assessment
                          digest/proposals/trust, trust and visibility
                          consumption, denial posture —
                          identity-independent fields only
```

Plus population enumeration: FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS
enumerates exactly fixture + 2 canonical + 2 reproduction records.

### Fresh Execution Results (OS-process chain, 11 phases, all exit 0)

| Provider | foundation-persist | foundation-verify | FD enumerated/expected |
|---|---|---|---|
| filesystem | 2/2 executions recorded | PASS | 5/5 |
| sqlite | 2/2 | PASS | 5/5 |
| postgres | 2/2 | PASS | 5/5 |

Both canonical executions on every provider:
`exists=true retrieved=true sha256_match=true contract_valid=true
collision_fail_closed=true reproduction_match=true PASS`.

The persisted FD record SHA-256 values are identical across all three
providers (`faf4b4633ea3da16…` for det-001, `01986c4cde0d61d9…` for
det-002) — cross-provider byte determinism of the persisted artefact.

Three-way cross-provider comparison
(`foundation-compare` over the three per-provider reports):

```text
filesystem vs sqlite      AGREE
filesystem vs postgres    AGREE
sqlite     vs postgres    AGREE
FOUNDATION RESTART EQUIVALENCE: PASS
```

In-process restart tests (same phases, provider close/reopen):
filesystem, sqlite and postgres all PASS, including the deterministic
governance-linkage assertion (det-001 links 2, det-002 links 0) on
every provider. PostgreSQL legs ran and passed, not skipped.

### Deterministic Linkage Ordering Dependency

At foundation-persist time, determination-verify's reproduction
determination (`fb-governance-records-det-r001`, proposal =
`ff-evolution-candidate-det-001`) already exists, so the det-001
foundation execution links 2 governance records and det-002 links 0 —
identically on every provider. This ordering dependency is part of the
chain definition and is documented in the chain header.

## Part B — DI-4 Trigger Analysis (IO-4)

DI-4 (store-semantics modification discipline) remains armed. The
trigger analysis was repeated at execution, as required by the :7:2
commission inheritance:

```text
internal/store/            UNTOUCHED — no file modified
internal/contract/gen/     UNTOUCHED — no file modified
contracts/                 UNTOUCHED — no file modified
generated fixtures         UNTOUCHED — registergen -verify PASS
                           (empty diff)
```

All persistence rode the certified Store seam: the FD trigger-event
record is a register-derived artefact class (the FD class exists in
Register Revision 11) persisted through the ordinary Persist pipeline
with its admission policy intact. No store-semantics, admission-policy
or generated-layer change was required or made.

**Disposition: DI-4 NOT ACTIVATED** — consistent with the :7:2
disposition. DI-4 remains armed for any future work that touches
`internal/store` or other trigger surfaces defined by prior authority
acts; the :7:0 W-2 test-budget watch item is carried forward,
non-blocking.

## Conclusion

SD-1 is executed for the foundation surface: an 11-phase certified
chain exits 0 on all three providers with three-way equivalence, and
DI-4 was not activated. S-5 (SD-1 integration) is satisfied; IO-4 is
honoured.
