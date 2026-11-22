# ECOS-F:7:2
# D-2 Persistence Report (S-2/S-3)

## Status

Deliverable of ECOS-F:7:2 (F-F persistence and proposal persistence; charter
scope IS-2). This report records the persistence behaviour of the
determination artefact estate: what persists, through which seam, with
which fail-closed guarantees, and what evidence each persistence event
produces.

## Persistence Surface

Determination artefacts persist through the certified `store.Store` seam —
the same seam certified by CP-1 and exercised by every prior tranche. No
new storage mechanism, no provider-specific path and no store-semantics
change was introduced.

```text
propose     persists one FF-EVOLUTION-CANDIDATE per successful execution
determine   persists one FB-GOVERNANCE-RECORDS per successful execution
```

Both persist through `store.Store.Persist` with the full certified admission
policy: layer-1 validation, identity assignment, duplicate rejection.

## Round-Trip Verification (Fail-Closed)

Every persistence event is verified inside the same execution before the
outcome reports success:

```text
Persist        candidate / governance document
Retrieve       same record reference
Byte identity  retrieved bytes must equal persisted bytes
Layer-1 valid  retrieved document must pass ValidateLatticeDocument
```

Any round-trip failure fails the execution closed — a candidate or
governance record that cannot be read back byte-identical and valid is
never reported as produced (`round_trip_verified` is only emitted on
success). Covered by `TestProposeCandidateRecordVerification` and
`TestDeterminePositive`.

## Identity Collision Posture

Record identity is assigned by the certified store discipline. Re-executing
a canonical request after its record persists collides fail-closed at the
record identity:

```text
error class  ET-1 (structural)
rule         "" (identity-level)
detail       "record already exists: <class>/<id>"
```

Covered by `TestReExecutionCollidesFailClosed` (in-process) and by the
restart chain's collision measurement across every provider (D-6). The
collision is ET-1 at the record identity — records are never overwritten.

## Denials Persist Nothing

Every denial path persists nothing. Verified by
`TestProposeSubjectNotRealisedDenial`, `TestProposeEvidenceNotRealisedDenial`,
`TestDetermineProposalNotRealisedDenial`, `TestDetermineSubjectNotRealisedDenial`
and `TestVisibilityDeniedContentFree`, each asserting unchanged enumeration
counts for both determination classes after denial executions. Denial
outcomes omit transition context, persistence evidence and governance-act
transcription entirely.

## Provider Equivalence of the Persistence Estate

`TestDeterminationProviderEquivalence` executes the same ordered propose /
determine / denial steps against Filesystem, SQLite and PostgreSQL and
verifies byte-identical candidate and governance documents, identical
record references and identical outcome payloads across all three
providers. PostgreSQL ran and passed (server reachable; not skipped).

## DI-4 Posture

The commission expected `internal/store` to be touched (DI-4 activation).
Execution found no store-semantics change necessary: the determination
surface rides the certified `store.Store` seam exactly as certified.

```text
git status  only cmd/lattice/main.go, cmd/restartcheck/main.go,
            internal/invocation/invocation.go modified (tracked);
            internal/determination/, internal/restart/determination*.go
            new (untracked)
internal/store          UNCHANGED
internal/contract/gen   UNCHANGED
contracts/              UNCHANGED
```

DI-4 NOT ACTIVATED. Trigger analysis is recorded in D-6.

## Conclusion

F-F persistence and proposal persistence exist as executable behaviour over
the certified Store seam with fail-closed round-trip verification, ET-1
identity collision, nothing-persists-on-denial and three-provider byte
equivalence. S-2 and S-3 are satisfied.
