# ECOS-F:6:4 D-7 — Repository Truth & Verification Report

Execution deliverable, produced under the ECOS-F:6:4 commission (S-7).
Verifies that implementation claims map to executable code, tests,
fixtures and results; documentation is never implementation. Submitted
for the ECOS-F:6:4 Disposition Review; no self-acceptance occurs.

---

# 1. Repository-Truth Inspection

- Every corpus expectation is **data** (`expect:` mappings) asserted by
  executable gates — no fixture logic, no narrative conformance.
- Every fixture listed in `index.yaml` exists; every fixture in the
  tree is listed (bidirectional orphan check, both estates).
- No production code was modified by this work unit (C-10): the new Go
  is limited to `internal/discovery/corpus_test.go` and
  `internal/query/corpus_test.go` plus fixture/seed data. Existing
  tests, `internal/behaviour/*`, `internal/store/*`, contracts and
  register files are untouched (layer-1 unchanged — AC-34).
- The claim → reality mapping for IA-04 §1–§18 is carried in D-3 §2;
  every cited artefact was verified to exist.

# 2. Verification Battery (fresh execution, this work unit)

| Check | Result |
|---|---|
| `go build ./...` | PASS |
| `go vet ./...` | PASS |
| `go test ./...` | **PASS — 1293 test executions, 0 failures** (6:3 accepted baseline 1192; +101 from the corpus gates) |
| `go run ./cmd/registergen -verify` | PASS (empty diff — Register Revision 11 unchanged) |
| `go run ./cmd/behaviourgen -verify` | PASS (empty diff, 0 orphans) |
| `go run ./cmd/certify` (CP-1 structural floor) | PASS |

# 3. Required-Testing Coverage (T-1..T-29)

| Commission testing | Discharging evidence |
|---|---|
| T-1..T-4 discovery positive/denial/boundary/determinism | Discovery corpus gates + conformance gate assertions (D-1 §5); determinism via byte-identical re-execution |
| T-5..T-8 query positive/negative/boundary/dark-path | Query corpus gates (D-2 §5); dark-path matrix (D-4) |
| T-9..T-11 IA-04 clause/conformance/unallocated verification | `TestQueryCorpusIA04Coverage` (§1–§18 union, no untagged section) + D-3 matrix |
| T-12..T-14 visibility/trust/no-cache consumption | Corpus tallies (`visibility_evaluated/denied`, `trust_consumed/matched/evaluations`) + doctrine constants `VIS-EVAL-AT-ACCESS`, `TR-EVAL-AT-USE` asserted per evaluated outcome; 6:3 no-cache tests unchanged and passing |
| T-15..T-19 filesystem/sqlite/postgres conformance + equivalence + ordering equivalence | Corpus provider gates (D-5 §1) + compare phases (D-5 §3) |
| T-20..T-23 restart verification + equivalence | SD-1 chain 3 providers × 7 phases (D-5 §2) + 4 compare phases (D-5 §3) |
| T-24..T-27 CP-1 / CP-2 / register / corpus regression | CP-1 certify PASS; `go test ./...` 1293/0 (CP-2 corpus and behaviour families within); registergen/behaviourgen `-verify` PASS |
| T-28..T-29 discovery/query regression | 6:2/6:3 suites unchanged and passing within the 1293; discovery/query behaviour untouched (C-10) |

# 4. Claim → Reality Spot Verification

Worked examples (non-sampled claims are tabulated in D-1/D-2/D-3):

- `qry-positive-shape-count` declares the §15.2 posture; the conformance
  gate asserts the `results` key is absent from the payload and
  `count` matches — executable, not documentary.
- `dis-neg-ia04-from` declares the B-8/B-9 boundary; the conformance
  gate asserts ET-1 with `E-UNKNOWN-FIELD` and no persisted record.
- The §11 population invariant runs on every fixture (both estates):
  same-store snapshot after seeding equals the snapshot after
  execution — byte-identical populations, no artefacts written.

# 5. Completeness Statement

The repository is the truth: every acceptance claim in this work unit
resolves to an executable check with a fresh PASS result recorded
above; no claim rests on documentation alone.

End of D-7.
