# ECOS-F:5:4 D-5 — Determinism & Regression Report

Work unit ECOS-F:5:4; scope S-6 (determinism verification). Deliverable
D-5 per the commission. Status: Submitted for Authority Disposition
Review (no self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Determinism surfaces | generation, fixture bytes, index bytes, semantic evaluation evidence, runtime evaluation evidence, provider round-trip evidence |
| Regression posture | full battery re-executed after expansion; all prior capabilities intact |
| Result | all determinism gates PASS; regression battery all PASS |

## 2. Generation & Corpus Determinism (S-6: generation stability)

| Gate | Mechanism | Result |
|---|---|---|
| `TestGenerationDeterminism` | `Render()` executed twice; all 30 artefacts (29 fixtures + index) compared pairwise | PASS — byte-identical |
| `TestCorpusGateEmptyDiffZeroOrphans` | on-disk corpus vs regenerated corpus; index ↔ directory bidirectional agreement | PASS — empty diff, 0 orphans |
| `go run ./cmd/behaviourgen -verify` | repository-level corpus gate | PASS — empty diff, 0 orphans |
| Index byte-stability | `omitempty` on the new index fields keeps the 12 pre-existing entries' serialisation unchanged; `yaml.v3` map-key ordering keeps `runtime_params` deterministic | verified — regeneration of unchanged declarations produces identical bytes |

Generation remains a pure function of the register and the layer-1
positive fixtures; ECOS-F:5:4 added declaration fields without adding
any non-deterministic input (no timestamps, no map iteration in render
order).

## 3. Evaluation Determinism (S-6: result & evidence stability)

| Gate | Mechanism | Result |
|---|---|---|
| `TestBehaviouralCorpusEvaluation` (existing) | semantic evaluation of every fixture against its declared view; headline mechanically verified | PASS — 29/29 |
| `TestBehaviourRuntimeFixtureDeterminism` (NEW, ECOS-F:5:4) | every runtime-declared fixture executed twice through `Runtime.Evaluate`; `Evidence()` outputs compared byte-for-byte | PASS — 22/22 runtime fixtures byte-identical across executions |
| `TestProviderRoundTripEvaluation` (existing) | for every accepted fixture: persist → retrieve → re-evaluate; round-trip evidence must equal direct evidence | PASS — evidence invariance over provider round-trip |

Result stability and evidence stability are therefore demonstrated at
both evaluation layers: the semantic engine and the behaviour runtime
produce byte-identical evidence for identical inputs, including across
persistence round-trips.

## 4. Regression Battery (T-19/T-20; AC-30..AC-32)

Executed after corpus regeneration, in full:

| Command | Result |
|---|---|
| `go build ./...` | PASS |
| `go vet ./...` | PASS |
| `go test ./...` | PASS — 13 packages ok; 1,019 top-level tests (baseline 1,017 + 2 new behaviourgen tests) |
| `go test ./internal/behaviour/` | PASS — 116/116 (ECOS-F:5:3 battery intact; zero regressions) |
| `go run ./cmd/registergen -verify` | PASS — REGENERATION GATE empty diff; Register Revision 11 unchanged; register linkage, index (401 entries, no orphans), error taxonomy, path, drift all PASS |
| `go run ./cmd/certify` | PASS — CERTIFICATION: PASS (CP-1 floor re-verified over the realised model) |
| `go run ./cmd/behaviourgen -verify` | PASS — empty diff, 0 orphans |

Every previous tranche capability remains intact: B-1 engine gates, B-2
ladder, B-3 relationship, B-4 collection, B-5 lifecycle, B-6 trust, B-7
visibility and X-12 consumption all re-executed through their package
suites with zero failures; the corpus gates additionally re-verify every
declared expectation on every run.

## 5. Result

Determinism holds at every layer of the corpus estate (generation,
fixtures, index, semantic evidence, runtime evidence, provider
round-trips) and the full regression battery passes with the CP-1
certification floor preserved.
