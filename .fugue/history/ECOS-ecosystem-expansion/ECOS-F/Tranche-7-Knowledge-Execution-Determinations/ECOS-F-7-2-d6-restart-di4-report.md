# ECOS-F:7:2
# D-6 Restart & DI-4 Report (S-5 / W-2 / W-3)

## Status

Deliverable of ECOS-F:7:2 (SD-1 integration; commission S-5; watch items
W-2 DI-4 activation, W-3 SD-1 discipline). This report records the SD-1
restart validation of the determination estate and the DI-4 activation
assessment.

## SD-1 Chain (OS-Process Discipline)

The certified Terminate Process chain was extended additively
(`internal/restart/determination.go`, `cmd/restartcheck` phases
`determination-persist` / `determination-verify` / `determination-compare`,
flag `-detmanifest`). Chain order (authoritative):

```text
persist → enumerate-verify → discovery-persist → discovery-verify →
determination-persist → determination-verify → query-persist →
query-verify → verify
```

determination-verify is population-mutating (reproduction records) and
never disposes postgres; it must precede the query phases and always
precede verify (which disposes postgres).

Chain mechanics per provider:

```text
determination-persist   separate OS process: reopens durable storage,
                        seeds the determination population (inline
                        constants of the evidence — assertion
                        asrt-det-001 with Fact Status Evidenced,
                        relationship fa-relationship-det-001 with
                        Relationship Acceptance State Proposed, two
                        FF-EVOLUTION-EVIDENCE records bound to their
                        subjects), executes canonical P1 (assertion
                        Evidenced→Authorised), P2 (relationship
                        Proposed→Evidenced), D1 (governance act over
                        candidate det-001) and records each outcome
determination-verify    further separate OS process: (a) every candidate
                        and governance record survives the restart
                        byte-identical and layer-1 valid (SHA-256 against
                        the manifest), (b) re-execution of every canonical
                        request collides fail-closed at the record
                        identity (ET-1), (c) fresh-identity reproduction
                        requests (RP1/RP2/RD1) reproduce the recorded
                        outcomes identity-independently (transition,
                        governance act transcription, trust/visibility
                        evidence, semantic tallies, proposal digest —
                        record refs excluded), (d) FF-EVOLUTION-CANDIDATE
                        and FB-GOVERNANCE-RECORDS enumerate exactly the
                        expected populations
```

No trust postures are seeded: trust resolves None with zero matched
postures (lawful) and reproduces identically across the restart.

## Chain Results (executed this session, all separate OS processes)

```text
filesystem   all 9 phases exit 0; determination-verify PASS
             (3/3 executions; candidates 5/5; governance 3/3)
sqlite       all 9 phases exit 0; determination-verify PASS
             (3/3 executions; candidates 5/5; governance 3/3)
postgres     all 9 phases exit 0; determination-verify PASS
             (3/3 executions; candidates 5/5; governance 3/3)

determination-compare (three-way):
  filesystem vs sqlite      AGREE
  filesystem vs postgres    AGREE
  sqlite     vs postgres    AGREE
  DETERMINATION RESTART EQUIVALENCE: PASS
```

Candidate expectation 5 = 1 corpus fixture + 2 canonical + 2 reproduction;
governance expectation 3 = 2 corpus fixtures + 1 canonical + 1
reproduction.

## In-Process Analogue Tests

`internal/restart/determination_restart_test.go` (24 restart tests total
across the package, all passing) exercises the same phases in-process with
provider close/reopen:

```text
TestDeterminationRestartFilesystem   PASS
TestDeterminationRestartSqlite       PASS
TestDeterminationRestartPostgres     PASS (ran; not skipped)
TestCompareDeterminationReportsAgreement  PASS (agreement + divergence +
                                     empty-input rejection)
```

## SD-1 Discipline — EXECUTED

All restart evidence derives from fresh-process execution over durable
storage reopened across OS process boundaries. No in-memory carry-over
exists in any measurement. SD-1 is recorded as EXECUTED.

## DI-4 Activation Assessment (W-2)

The commission recorded DI-4 as expected to activate for the first time
during this work unit (expected trigger: `internal/store` touched through
F-F persistence implementation). Execution assessment:

```text
internal/store            UNCHANGED (zero diff)
internal/contract/gen     UNCHANGED (zero diff)
contracts/                UNCHANGED
tracked modifications     cmd/lattice/main.go (+32),
                          cmd/restartcheck/main.go (+175),
                          internal/invocation/invocation.go (+3)
new packages              internal/determination/ (additive),
                          internal/restart/determination*.go (additive)
```

DI-4 NOT ACTIVATED.

Trigger analysis: the determination surface required no store-semantics
change because determination persistence rides the certified `store.Store`
seam exactly as certified — Persist / Retrieve / Exists / Enumerate with
the certified admission policy, identity discipline and round-trip
guarantees already provide everything the F-F artefacts need. The :7:0
roadmap expectation ("(internal/store touched)") is thereby recorded as
divergent-from-execution: the DI-4 trigger condition (a store-semantics
modification) simply did not arise. DI-4 remains armed for any future work
unit that modifies `internal/store` or other trigger surfaces defined by
prior authority acts (charter approval act: "DI-4 is expected to activate
whenever future work touches internal/store or other trigger surfaces").
The registration test budget for DI-4 was therefore not consumed.

## Register Revision 11 (W-1)

```text
go run ./cmd/registergen -verify   PASS — empty diff
contracts/ and generated fixtures  unchanged
```

Register Revision 11 UNCHANGED.

## Conclusion

The determination estate is restart-resilient and three-provider
equivalent under the certified SD-1 discipline. SD-1 EXECUTED; DI-4 NOT
ACTIVATED (with recorded trigger analysis); Register Revision 11
UNCHANGED; CP-3 and M-4 preserved throughout.
