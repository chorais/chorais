# F18-5-D3 — CLI-to-Service-to-Mesh End-to-End Evidence

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D3 of 12 (workstream F18-5-B)
Status: COMPLETE

Scope: integrated CLI → F18-3 service → F18-2 trust/delegation → F18-4 Mesh → receiving-node governance → attributable outcome, exercised over real boundaries. Harness: `internal/f18integration/e2e5_test.go`.

## Evidence standard compliance

- **Real CLI binary**: the production `lattice` binary is built to `t.TempDir()` and executed as a real process for the CLI legs (E2E5-01..03). The production CLI command surface was NOT expanded; where no production command traverses the complete chain, the harness uses the real exported APIs (permitted by commission §4 F18-5-B).
- **Real boundaries**: at least one positive (E2E5-05, 1.98s — real exchange work observed) and one negative (E2E5-06, 1.63s) scenario exercise the real local service and loopback Mesh transport boundaries rather than mocked peer calls.
- **Explicit profile**: protected commands require explicit `--profile` selection; no implicit privileged profile exists.

## Population and disposition

| Case | Test of record | Result | Observed behaviour |
|---|---|---|---|
| E2E5-01 | TestE2E501ExplicitCLIProfileAuthenticatesToRealService | PASS | Explicit CLI profile authenticates against the real service |
| E2E5-02 | TestE2E502MissingProfileRefused | PASS | Missing profile refused |
| E2E5-03 | TestE2E503InvalidProfileRefused | PASS | Invalid profile refused |
| E2E5-04 | TestE2E504ServiceCredentialMeshExchangeSucceeds | PASS | Real service-to-Mesh exchange over loopback with a service credential |
| E2E5-05 | TestE2E505CompletePositiveChainSucceeds | PASS | Complete positive execution chain: CLI profile → service → trust/delegation → Mesh → receiving-node governance → attributable outcome |
| E2E5-06 | TestE2E506CompleteNegativeChainRefused | PASS | Complete negative chain refused (typed refusal at the correct boundary) |
| E2E5-07 | TestE2E507ClientSuppliedIdentityImpersonationRefused | PASS | Client-supplied identity cannot impersonate |
| E2E5-08 | TestE2E508ServiceCredentialCannotImpersonateUser | PASS | Service credential alone cannot impersonate a user |
| E2E5-09 | TestE2E509GovernanceRefusalDecisiveOverValidTrust | PASS | Receiving-node governance refusal decisive over valid peer trust |
| E2E5-10 | TestE2E510CompleteIntegratedAttributionPreserved | PASS | Complete cross-boundary attribution preserved; AB-3 golden signature preserved by the test name of record |

10/10 PASS. Population: 10 cases = commission matrix §9 exactly.

## Mandatory conditions discharged

Explicit `--profile` selection (01–03); valid credential resolution (01, 05); no implicit privileged profile (02/03 negatives); no plaintext secret output (PS5-12, D6); correct authenticated principal (01, 05); correct calling-service attribution (04, 10); valid delegation where required (05, 06); receiving-node trust evaluation (05, 09); receiving-node governance evaluation (05, 09); complete request correlation (10 — with the PR-1 request-correlation-ID limitation recorded in D6, correlation by operation class and evaluation instant per the closed static-detail posture).

## Preservation

`cmd/lattice` untouched (no command-surface expansion); `internal/profile` untouched; `internal/service` untouched; `internal/mesh` transport consumed unchanged. Zero product-line changes.

*End of F18-5-D3.*
