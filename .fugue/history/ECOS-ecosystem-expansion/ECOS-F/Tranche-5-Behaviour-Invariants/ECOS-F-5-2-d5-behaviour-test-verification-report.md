# ECOS-F:5:2 — D-5 Behaviour Test & Verification Report

## Status

Submitted for Authority Disposition Review (Commission T-1..T-12; AC-6,
AC-9, AC-15..AC-20). Verification deliverable. Every figure below was
re-executed fresh on 2026-11-20 in the realised-model repository
`lattice` (uncommitted working tree; no commit made).

## 1. Verification Battery (fresh, 2026-11-20)

```text
go build ./... && go vet ./...        PASS (clean; no diagnostics)
go test ./internal/behaviour/ -v      PASS — 85 tests, 85 --- PASS lines
go test ./...                         PASS (all packages ok; no failures)
go run ./cmd/registergen -verify      PASS (REGENERATION GATE: PASS —
                                      empty diff; layer-1 corpus
                                      byte-identical)
go run ./cmd/certify                  PASS (CERTIFICATION: PASS — full
                                      CP-1 battery incl. negative
                                      rejection population)
go run ./cmd/behaviourgen -verify     PASS (BEHAVIOURAL CORPUS GATE:
                                      PASS — empty diff, 0 orphans)
```

Test inventory: `behaviour_test.go` (1,198 lines) + `integration_test.go`
(184 lines) = 1,382 test lines; 85 passing tests over 4 behaviour
families plus the gate battery and integration.

## 2. T-1..T-12 Mapping

| Test | Disposition | Evidence |
|---|---|---|
| T-1 positive behaviour execution | SATISFIED | 23 positive-path tests across B-2..B-5 (e.g. `TestLadderPromotePositive`, `TestRelationshipTransitionPositive`, `TestCollectionMembershipPositive`, `TestMachineTransitionOperational`) |
| T-2 negative behaviour execution | SATISFIED | 51 negative-path and withheld-posture tests across B-2..B-5 (e.g. `TestLadderPromoteDownward`, `TestRelationshipTransitionInvalidEdge`, `TestCollectionMembershipInvalidType`, `TestMachineTransitionInvalidTarget`) |
| T-3 invalid transition rejection | SATISFIED | rejected transitions across all four machines: `TestRelationshipTransitionInvalidEdge`, `TestRelationshipTransitionTerminal`, `TestRelationshipTransitionInvalidTarget`, `TestRelationshipAcceptanceStasis`, `TestCollectionLifecycleTerminal`, `TestCollectionLifecycleInvalidTarget`, `TestMachineTransitionInvalidEdge`, `TestMachineTransitionInvalidTarget`, `TestMachineSequenceViolation` |
| T-4 fail-closed behavioural paths | SATISFIED | gate battery (5 tests: not-YAML, not-envelope, layer-1 conformance, unknown action, class-without-behaviour) plus withheld/ghost paths (`TestLadderPromoteSkipRung`, `TestLadderPromoteToEvidenced`, `TestLadderDemoteUnknownClass`, `TestRelationshipAcceptanceMove` (adjacency withheld), `TestCollectionMembershipWithoutView`, `TestCollectionMembershipMemberUnresolved`, `TestCollectionParentUnresolved`, `TestCollectionMergeSourceUnresolved`, `TestCollectionLifecycleUnratifiedEdge`, `TestCollectionLineageConsistencyWithoutView`, `TestMachineRecordSubjectUnresolved`, `TestMachineSequenceWithoutView`) |
| T-5 fact-status evaluation execution | SATISFIED | 19 B-2 tests (D-1 §5) |
| T-6 relationship lifecycle execution | SATISFIED | 13 B-3 tests (D-2 §5) |
| T-7 collection-behaviour execution | SATISFIED | 31 B-4 tests (D-3 §5) |
| T-8 lifecycle-state-machine execution | SATISFIED | 15 B-5 tests (D-4 §6) |
| T-9 behaviour determinism | SATISFIED | per-family `TestLadderDeterminism`, `TestRelationshipDeterminism`, `TestCollectionDeterminism`, `TestMachineDeterminism` (repeat-run evidence byte-identical); whole-run integration determinism (`TestIntegrationWholeCorpus` second pass byte-identical per fixture) |
| T-10 provider verification where applicable | NOT APPLICABLE — with basis | the behaviour package operates over corpus views in-process; no provider interaction surface is created or modified by ECOS-F:5:2; `internal/store/**` untouched (DI-4 not triggered). Provider-scoped populations remain positioned at 5:3/5:4/5:5 per CP-2 preparation (FO-3/CO-3/CO-4/RS-1/RS-2/PE-1..PE-3) |
| T-11 runtime integration verification with the Layer-2 engine | SATISFIED | `TestIntegrationWholeCorpus`: the integration action (FA-ASSERTION→CHALLENGE, FA-RELATIONSHIP→CHALLENGE, FA-COLLECTION→LINEAGE-CONSISTENCY, FC-LIFECYCLE-STATE-RECORDS→RECORD) evaluated over the index-ordered accepted population; every evaluation Held; zero violations over positive structural fixtures; every challenge produced ≥1 review proposal; every chartered behaviour class present. Coverage `map[FA-ASSERTION:1 FA-COLLECTION:1 FA-RELATIONSHIP:1 FC-LIFECYCLE-STATE-RECORDS:1]` — exactly one accepted positive fixture per implemented class over the 42-fixture accepted population |
| T-12 direct tests for modified generator/store internals where DI-4 applies | NOT APPLICABLE — with basis | DI-4 not triggered: `internal/contract/gen` and `internal/store` were not modified by this work unit (verified by working-tree inventory; D-6 §2). No direct-test obligation arises |

## 3. Gate Battery (behaviour envelope)

| Test | Gate verified |
|---|---|
| `TestGateNotYAML` | BEHAVIOUR-GATE-ENVELOPE — malformed payload refused (`"{invalid: [unclosed"`) |
| `TestGateNotEnvelope` | BEHAVIOUR-GATE-ENVELOPE — non-envelope document refused |
| `TestGateLayer1Conformance` | BEHAVIOUR-GATE-LAYER-1 — layer-1-invalid payload refused via generated validators (`gen.ValidateLatticeDocument`) |
| `TestGateUnknownAction` | BEHAVIOUR-GATE-ACTION — unknown action for a behaviour class refused |
| `TestGateClassWithoutBehaviour` | BEHAVIOUR-GATE-ACTION / CLASS-SCOPE — a register class with no chartered behaviour surface is refused ("carries no chartered behaviour surface") |

## 4. Determinism (T-9)

Determinism is evidenced at two levels:

1. **Per-behaviour**: each family exposes a determinism test that
   executes its action set twice against the shared corpus and compares
   `Evidence()` byte-for-byte (`TestLadderDeterminism`,
   `TestRelationshipDeterminism`, `TestCollectionDeterminism`,
   `TestMachineDeterminism`).
2. **Whole-run**: `TestIntegrationWholeCorpus` renders evidence for the
   full integration pass, re-executes the pass, and requires
   byte-identical evidence for every fixture (`integration evidence %d
   is not byte-identical across runs` on any divergence).

## 5. ECOS-F:5:1 Runtime Verification Addendum

`TestIntegrationFiveOneRuntimeContinuity` (commission addendum; no
self-remediation authority) verified:

```text
corpus continuity:        Classes=43 Implemented=42 Determined=1
                          (Register Revision 11 population intact)
invariant continuity:     Invariants=259 (the 5:1 classified corpus)
runtime integration:      the behaviour runtime shares the 5:1 corpus
                          instance — a second semantic.New() engine and
                          a second behaviour.New() runtime observe the
                          same register Revision (no divergent-runtime
                          observation)
provenance continuity:    corpus classification header retains its
                          ECOS-F:5:1 provenance
```

**No discrepancy was reported.** The behaviour surfaces delivered by
ECOS-F:5:1 exist as executable code artefacts (`internal/semantic`
engine, exercised throughout the 81-test battery) and are not solely
framework definitions; the 5:2 behaviours integrate over them (exercised
throughout the 85-test battery). The
continuity between Invariant Evaluation and Family Behaviour Evaluation
required for M-3 is thereby evidenced.

Defensive-branch note: the B-5 malformed-reference branches
(LC-SUBJECT-UNRESOLVED well-formedness; LC-SEQUENCE-NO-SUBJECT) are
unreachable over layer-1-valid payloads — a malformed typed reference is
refused at BEHAVIOUR-GATE-LAYER-1 (probed and confirmed). The reachable
unresolved paths are directly tested (ghost posture).

## 6. Corpus and Boundary Integrity

- `registergen -verify` empty diff — the layer-1 corpus and Register
  Revision 11 are byte-identical to the certified state (AC-21).
- `behaviourgen -verify` empty diff, 0 orphans — the behavioural corpus
  extension strategy holds (AC-13).
- `certify` PASS — CP-1 floor held at the behaviour advance (AC-22
  floor position; CO-2).
- Layer-1 validation is consumed (`gen.ValidateLatticeDocument` at the
  layer-1 gate), never modified (AC-22).
- No governance outcome kind exists in the outcome taxonomy; all
  governance-bound outcomes are emitted as proposals (AC-25; D-1..D-4
  governance sections).

## 7. Disposition

**T-1..T-12 — DISPOSITIONED.** Eight of twelve test classes SATISFIED
with named passing tests; two NOT APPLICABLE with recorded basis
(T-10, T-12); T-11 evidenced at whole-corpus level. 85/85 tests PASS;
all certification gates PASS fresh. The behavioural verification battery
required by the commission exists and passes.
