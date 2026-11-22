# ECOS-F:4:V-01 — D-6 Test Sufficiency Assessment

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective

Assess the quality of the verification model itself. The question is not "do tests exist?" but: **would the current test estate reasonably detect a defect introduced into the realised model?**

## 2. Coverage Census (AC-16)

Fresh `go test -cover ./...` during this review:

| Package | Coverage |
|---|---|
| internal/identity | 100.0% |
| internal/registergen | 86.2% |
| internal/assertion | 80.0% |
| internal/store/sqlite | 80.6% |
| internal/store/postgres | 76.9% |
| internal/restart | 72.2% |
| internal/certify | 71.2% |
| internal/harness | 67.5% |
| internal/store/fs | 67.7% |

**Honest gaps (recorded, not concealed):**

- `internal/contract/gen` and `internal/store` have **no direct test files** (0.0% as reported). They are exercised indirectly and continuously: the generated registry is consumed by every harness, conformance, certification and restart run; `internal/store` is exercised through the three provider test suites and restart validation. The generated package is additionally guarded by the regeneration determinism and byte-stability gates (D-7 §3) and by `certify` REGISTER LINKAGE.
- `cmd/*` are thin CLI wrappers (0.0% coverage); `cmd/lattice/main.go` is a stub (`func main() {}`).

## 3. Test Census

93 test functions across the estate: store 42 (incl. per-provider dark tests: corrupt record after restart, tampered identity row, invalid direct insert; `CrossProviderRestartEquivalence`; `TwoPhaseRestart{Filesystem,Postgres,Sqlite}`), assertion 14, harness 10, restart 8, registergen 7, tests/ 7, certify 3, identity 2.

Register-integrity tests include `ValidateRegisterTypedTargetsResolve`, `ValidateRegisterFABRICControls`, `ValidateRegisterRevisionEnvelope`; generator guard tests include `DeterminedNoDerivationClassNotAdmissible` (FF-A guard at admission) and `ImplementedClassesMultiClassCapable`; certification self-checks include matrix, orphan and breach detection.

## 4. Fixture Corpus Sufficiency (AC-17, AC-18)

401 fixtures = 42 positives + 359 negatives. Verified per-family counts:

| Family | Count | Note |
|---|---|---|
| positive-full (golden) | 42 | One per realised class |
| unknown-field | 42 | Uniform rejection family |
| missing-required | 42 | Uniform rejection family |
| cardinality | 42 | Uniform rejection family |
| malformed-value | 42 | Uniform rejection family |
| yaml-profile-alias | 42 | Uniform rejection family |
| version-violation | 42 | One per class, revision 99 — envelope rejection |
| enum-violation | 29 | Every class with a closed enum; FF's 7 classes have none — recorded-not-enumerated posture by design (FF-G-3) |
| ref-untyped / ref-wrong-type / ref-embedding | 20 each | Typed-reference enforcement |
| ref-null | 17 | Exactly-one reference absence |
| min-count | 1 | The sole `two-or-more` field |

Dark/negative breadth assessment: every realised class carries at least six distinct rejection families targeting its own registry entry, so a defect in any class's validator encoding (unknown-field tolerance, required enforcement, cardinality, value typing, envelope, enum) would be detected by that class's own fixtures. Typed-reference defects are caught by the 60 reference negatives plus 18 ref-null/min-count fixtures, and additionally by the live composite corpus (D-2 §3).

## 5. Golden Tests (AC-17)

Golden-posture evidence is regeneration-based rather than snapshot-based:

- Empty-diff regeneration demonstrated (ECOS-F:4:0, 4:6): re-running the generator over the ratified register produces byte-identical output with no diff.
- Deterministic reruns / byte-identical two-run generation: `GenerationDeterministicAcrossRuns`, `RegenerationGate` (registergen tests); certification DRIFT gate.
- False-positive risk: low — golden checks compare generator output against itself and the repository, not against hand-maintained snapshots that could drift.

## 6. Integration & Lifecycle Coverage (AC-19)

- Provider coverage: all three certified providers, per-class (D-4).
- Restart coverage: separate-process SD-1 restart validation per provider + three-way equivalence.
- Compositional coverage: live composite admission corpus exercising cycles, multi-hop chains and rejection paths (D-2 §3).
- Lifecycle coverage: supersede lifecycle tests present in the store suites.
- Certification coverage: `certify` executes REGISTER LINKAGE, INDEX, REGENERATION, ERROR TAXONOMY, PATH, DRIFT gates over the full corpus.

## 7. Sufficiency Conclusion (AC-20)

**The test estate would reasonably detect a defect introduced into the realised model.** Basis:

1. Every realised class is probed by its own positive fixture and at least six rejection families derived from its own registry entry — a field-level encoding defect in any class is directly detectable.
2. The generator is pinned by determinism/byte-stability gates and the certification DRIFT gate — a generator regression is detectable without any fixture change.
3. Provider and restart surfaces are probed per class per provider with equivalence comparison — a provider-specific divergence is detectable.
4. Typed-reference and composition defects are probed by dedicated negative families and the live composite corpus.

Recorded limitations (observations, not blockers): the `internal/contract/gen` and `internal/store` packages carry no direct unit tests and rely on indirect coverage (OBS-V-01-F, D-8 §3); semantic invariant execution is intentionally outside ECOS-F:4 scope and therefore outside this estate (correctly routed to ECOS-F:5).

## 8. Acceptance Criteria Dispositions

| AC | Requirement | Disposition |
|---|---|---|
| AC-16 | Unit-test review complete | PASS — §2, §3, including honest gap disclosure |
| AC-17 | Golden-test review complete | PASS — §5 |
| AC-18 | Dark-test review complete | PASS — §4 |
| AC-19 | Integration-test review complete | PASS — §6 |
| AC-20 | Coverage-sufficiency conclusion reached | PASS — §7: sufficient, with two recorded observations |

## 9. Completion-Statement Contribution

Test sufficiency is assessed against the detection question posed by the commission, with a positive conclusion and explicitly recorded limitations. This assessment feeds D-8.
