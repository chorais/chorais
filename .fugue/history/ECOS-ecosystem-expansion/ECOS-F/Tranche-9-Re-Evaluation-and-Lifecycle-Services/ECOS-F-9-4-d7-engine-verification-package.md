# ECOS-F:9:4 — D-7: Engine Verification Package

> Deliverable of ECOS-F:9:4 (commission §4 D-7). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §6 Test Requirements
> (T-GOLD-1..3, T-DARK-1..5, T-INT-1..5; AC-9-4-7..9, AC-9-4-16).
>
> **Status: REALISATION CANDIDATE** — all tests committed and executable;
> not ratified.

## 0. Position in the estate

D-7 is the committed, executable verification corpus for the RE-EVALUATE
engine realisation: `lattice/internal/reeval/reeval_test.go` — 15 test
functions, all committed, all passing. Every test consumes the
certified estate exactly as certified (fs provider, Registry Seam
Revision 14, certified understanding and assertion paths) with
deterministic canonical ULID identities (identity issuance remains out
of scope, IA-01 §15).

## 1. Golden corpora (T-GOLD-1..3)

| Corpus | Content | Result |
|---|---|---|
| T-GOLD-1 | Outcome corpus: ≥3 independent examples per outcome class — RO-1 (three Understanding successor scenarios + one assertion successor), RO-2 (three direct admits at admission grade), RO-3 (FB/FF/Understanding inputs), RO-4 (three review-due surfaces), RO-5 (dangling trigger, dangling input, pause scope); every executed outcome admits exactly one record | **PASS** |
| T-GOLD-2 | Deterministic replay corpus: equivalent requests with identical pinned inputs across fresh roots produce **byte-identical records** (yaml.Marshal comparison) and identical digests; duplicate evaluation of the identical request is refused by the certified ET-1 posture | **PASS** |
| T-GOLD-3 | Governance-safety corpus: zero direct grant paths, zero direct reconsideration paths, zero authority mutation paths — EV-9-X-4 over executed outcomes; routing `grants`/`executes`/`executed` all false; FB enumeration unchanged | **PASS** |

## 2. Dark corpora (T-DARK-1..5)

| Corpus | Content | Result |
|---|---|---|
| T-DARK-1 | Invalid-input corpus — 10 subtests: A-5 (zero inputs), A-2 ×3 (untyped / out-of-set / discovery-expression), empty scope, A-3 (trust vocabulary), A-6 (machinery vocabulary) → grade-2 typed ff9/ff8, **zero persisted**; A-1 (dangling input), A-7 (pause scope) → grade-1 RO-5, exactly one persisted each; A-4 (derivation read-only) | **PASS** |
| T-DARK-2 | Replay-corruption corpus: missing resolver-state → FM-1; nil-resolver **proceeds and digest-matches** (VL-9 honoured); missing scope-content → FM-1; inconsistent pinned inputs → FM-2; corrupt trigger origin → FM-1 | **PASS** |
| T-DARK-3 | Trust-violation corpus: FF-10 refusal persists nothing; trust-persistence / trust-cache / scheduler-driven-trust scope vocabulary → grade-2 refusal; replay over refused inputs → FM-4; EV-9-C-2 positive (refusal ledger unchanged) | **PASS** |
| T-DARK-4 | Boundary-violation corpus: SR-1 (zero-grant evidence over executed outcome), SR-3 (trust-state scope refused), SR-4 (AppendOnlyLineage append accepted, rewrite refused), SR-5 (closed typed target set only; carriage scan clean of `dp-6` source-mapping vocabulary) | **PASS** |
| T-DARK-5 | Undefined-outcome corpus: a hand-mutated `RO-9` outcome class is refused at admission with the INV-9-12 typed violation; nothing persisted | **PASS** |

## 3. Integration corpora (T-INT-1..5)

| Corpus | Content | Result |
|---|---|---|
| T-INT-1 | Understanding integration: RI-1 inputs are accepted F:8 artefacts through the certified path; contract compliance | **PASS** |
| T-INT-2 | Determination integration: RI-2 (assertion successor detection through the certified assertion path) and RI-3/RI-6 (FB/FF hand-built estate fixtures → RO-3, no successor surface) | **PASS** |
| T-INT-3 | Governance routing: proposal generation (RO-1), lifecycle-review generation (RO-4), without governance execution; zero governance records persisted | **PASS** |
| T-INT-4 | Provenance integration: CR-5 AppendOnlyLineage preservation | **PASS** |
| T-INT-5 | Replay compatibility: certified understanding replay posture consumed unchanged (deterministic producer, seam resolution, digest comparison) | **PASS** |

Plus **TestEvidenceBuildersAreConditional**: every evidence builder
errors when the behaviour it witnesses did not occur (FCQR-8-08 design
guidance honoured as guidance; ownership unchanged). **PASS.**

## 4. Execution evidence

```
$ go test ./internal/reeval/
ok  github.com/chorais/lattice/internal/reeval  0.316s
```

All 15 tests green: T-GOLD-1, T-GOLD-2, T-GOLD-3,
T-DARK-1 (10 subtests), T-DARK-2, T-DARK-3, T-DARK-4, T-DARK-5,
T-INT-1, T-INT-2, T-INT-3, T-INT-4, T-INT-5,
TestEvidenceBuildersAreConditional.

## 5. Regression posture

Neighbouring certified packages unaffected: `go test
./internal/understanding/... ./internal/assertion/...` PASS (the only
changes there are the additive `Path.Enumerate()` accessors — CR-9).

## 6. Finding

**F-9-4-D7-1.** The full commission-specified corpus is committed and
executable: all Golden, Dark and Integration tests pass (AC-9-4-7..9),
determinism is demonstrated (AC-9-4-10), and the corpus covers every
acceptance criterion's behavioural surface (AC-9-4-16).
