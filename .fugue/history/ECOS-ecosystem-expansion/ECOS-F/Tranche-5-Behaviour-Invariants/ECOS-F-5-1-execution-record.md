# ECOS-F:5:1 — Execution Record

## Work Unit

ECOS-F:5:1 Layer-2 Invariant Engine (first implementation work unit of
ECOS-F:5 Behaviour & Invariants; scope B-1; milestone M-3; certification
boundary CP-2).

## Commission

Recorded verbatim at `ECOS-F-5-1-commission-authority-act.md`
(recorded 2026-11-20). Commission date 2026-11-20; execution same day.

## Execution Method

Implementation work per the commission (Type: Implementation; Scope:
B-1), executed scope-by-scope (S-1..S-6) against the recorded authority
sources and repository truth:

- Authority sources applied: approved ECOS-F:5 charter (AM-1..AM-3
  incorporated); G-7 Layer-2 Validation Posture Amendment act;
  ECOS-F:5:0 deliverables (framework definition, behaviour inventory,
  routed-obligation reconciliation, design-input assessment,
  corpus-extension strategy, CP-2 preparation); ECOS-F:5:1 commission
  act (S-1..S-6, DI-1..DI-4, T-1..T-8, AC-1..AC-24, C-1..C-8).
- Implementation repository `lattice`: new code in
  `internal/semantic/` (1,686 lines: outcome, corpus, classify, view,
  engine), `internal/behaviourgen/` (785 lines: mechanical corpus
  generator), `cmd/behaviourgen/`, `cmd/semantic-matrix/`; behavioural
  corpus at `tests/fixtures/generated/behaviour/` (12 fixtures +
  index). No existing file created or modified.

## Work Performed

| Scope | Output |
|---|---|
| S-1 evaluation engine | D-1 — deterministic pipeline: fail-closed gates → routed field surfaces → direct evaluators → ghost observations; propose/observe-only posture embedded |
| S-2 corpus execution | D-2 — 259 invariants classified (50 direct evaluated per record; 209 doctrine-bound acknowledged; 2 routed surfaces); deterministic matrix |
| S-3 routed obligations | D-3 — OBS-4:3-C/4:4-C single reconciled obligation (locked element semantics); TemporalInstant bare-shape enforcement; X-12 untouched (destination 5:3) |
| S-4 ghost review | D-4 — OBS-V-01-D behaviour: typed refs unresolved against a supplied view → OBSERVATION proposals; layer-1 admission untouched; DI-1..DI-4 carried (DI-4 not triggered) |
| S-5 evidence & diagnostics | D-6 — fail-closed paths, NOT-EVALUABLE withholding, OBSERVATION proposals, nil-view zero-count skips; deterministic YAML evidence |
| S-6 corpus extension | D-5 — 12 fixtures + single index, 0 orphans, mechanical, add-only; strategy in first execution |
| D-7 | CP-2 impact: 8/8 components assessed; floor held (CP-1 battery PASS at behaviour advance) |
| D-8 | Completion statement TRUE; AC-1..AC-24 dispositioned; 5 recommendations |

## Deliverables Produced

```text
ECOS-F-5-1-commission-authority-act.md               (recorded commission)
ECOS-F-5-1-execution-record.md                       (this record)
ECOS-F-5-1-d1-layer2-invariant-engine-report.md
ECOS-F-5-1-d2-invariant-execution-matrix.md
ECOS-F-5-1-d3-routed-obligation-implementation-report.md
ECOS-F-5-1-d4-obs-v01-d-behaviour-assessment.md
ECOS-F-5-1-d5-behavioural-corpus-extension-report.md
ECOS-F-5-1-d6-test-verification-report.md
ECOS-F-5-1-d7-cp2-impact-assessment.md
ECOS-F-5-1-d8-execution-record-recommendations.md
```

Location: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-5-Behaviour-Invariants/`.

Matrix capture retained at `chorais:.fugue/work/semantic-matrix-capture.txt`
(verbatim `go run ./cmd/semantic-matrix`, 268 lines).

## Verification Executed (fresh, 2026-11-20)

```text
go build ./... && go vet ./...         PASS
go test ./...                          PASS (12 packages; 28 new tests)
go run ./cmd/registergen -verify       PASS (empty diff — layer-1 corpus byte-identical)
go run ./cmd/certify                   PASS (CP-1 battery, 401 fixtures)
go run ./cmd/behaviourgen -verify      PASS (empty diff, 0 orphans)
```

## Constraints Verification

- C-1 Register Revision 11 authoritative — untouched; regeneration
  gate empty diff (AC-15).
- C-2 CP-1 floor — full battery re-executed PASS at the behaviour
  advance (D-6 §2).
- C-3 CP-2 target — prepared, not executed (D-7).
- C-4 thirteen standing pauses unlifted — none touched (AC-20).
- C-5 Schema ≠ Governance; C-6 Engines Propose, Governance Decides —
  structural properties of the engine (D-1 §1.3).
- C-7 no governance outcome grantable — outcome taxonomy closed
  without governance kinds (D-1 §1.1).
- C-8 layer-1 admission policy unaltered — gate refusals recorded,
  never corrected; duplicate-identity detection is layer-2-only.

## Design-Input Carriage

DI-1 (OBS-V-01-A) acknowledged, not resolved; DI-2 (OBS-V-01-B)
acknowledged, not reclassified; DI-3 (OBS-V-01-C) posture honoured;
DI-4 (OBS-V-01-F) not triggered — `internal/contract/gen` and
`internal/store` untouched, verified by working-tree inventory (D-4 §2).

## Disclosures for Authority Review

1. Identity resolution is tiered over register-authority markers
   (IR-1 marker 37 / `Id` field 4 / sole exactly-one `Identifier`
   field 1 = 42/42) — a discipline extension beyond the 5:0
   single-marker assumption (D-1 §3).
2. Duplicate identity keys pass layer-1 and are detected as layer-2
   violations (node-level evaluation) — layer-1 deliberately not
   corrected (D-1 §4).
3. Min-refs prose surfaces without declared fields are withheld
   (NOT-EVALUABLE), never guessed; combination semantics needs an
   explicit destination (D-8 R-2).
4. The behavioural corpus is a distinct subdirectory with its own
   single index; the layer-1 index is unchanged and
   `registergen -verify` skips directories (verified) (D-5 §3).

## Disposition

**ECOS-F:5:1 — EXECUTION COMPLETE.** Submitted for Authority
Disposition Review. No self-acceptance occurs; the work unit is not
accepted by this record. Next authority activity per the commission:
ECOS-F:5:1 Disposition Review.
