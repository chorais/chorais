# F18-5-D2 — Identity, Service, Delegation and Trust Integration Evidence

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D2 of 12 (workstream F18-5-A)
Status: COMPLETE

Scope: integrated exercise of the accepted F18-1 (identity and credential lifecycle), F18-2 (delegation and Trust Fabric) and F18-3 (authenticated service admission) implementations through the F18-5 integration harness (`internal/f18integration/identity_authority_test.go`), using real exported APIs and real service fixtures over real boundaries.

## Population and disposition

| Case | Test of record | Result | Observed behaviour |
|---|---|---|---|
| IA5-01 | TestIA501ValidServiceCredentialAuthenticatesCorrectPrincipal | PASS | Valid service credential authenticates the correct principal |
| IA5-02 | TestIA502UnknownCredentialRefused | PASS | Unknown/invalid credential refused (typed 401-class refusal) |
| IA5-03 | TestIA503ExpiredCredentialRefused | PASS | Expired credential refused |
| IA5-04 | TestIA504RevokedCredentialRefused | PASS | Revoked credential refused |
| IA5-05 | TestIA505SuspendedPrincipalRefused | PASS | Suspended principal refused |
| IA5-06 | TestIA506ValidDelegatedExecutionSucceeds | PASS | Valid delegated user execution succeeds |
| IA5-07 | TestIA507MissingDelegationRefused | PASS | Execution without required delegation refused |
| IA5-08 | TestIA508ExpiredDelegationRefused | PASS | Expired delegation refused |
| IA5-09 | TestIA509RevokedDelegationRefused | PASS | Revoked delegation refused |
| IA5-10 | TestIA510BrokenDelegationChainRefused | PASS | Invalid/broken delegation chain refused |
| IA5-11 | TestIA511EffectiveAuthorityIntersectionEnforced | PASS | Effective authority never exceeds the intersection of credential scope, delegation scope, trust admission, governance and resource policy |
| IA5-12 | TestIA512GovernanceRefusalOverridesAuthenticationAndTrust | PASS | Governance refusal decisive over valid authentication and valid trust |

12/12 PASS. Population: 12 cases = commission matrix §8 exactly.

## Authority-distinction evidence

Every protected operation demonstrates the separation of: authenticated identity; credential scope; delegated authority; trust admission; governance permission; effective execution authority.

- A successful authentication response is never treated as an execution grant (IA5-12; E2E5-07).
- Credential-owner binding: a service credential acts as its owner only through a delegation bound to exactly that owner (RISK5-03, cross-referenced from D7).
- Delegation chains remain bounded; expiry and revocation of credentials, delegations and trust relationships are each enforced on subsequent requests (IA5-03/04/05/08/09).
- WS-B-3 governance refusal precedence preserved end to end (IA5-12, E2E5-09).

## Preservation

Accepted F18-1, F18-2 and F18-3 product surfaces (`internal/identity`, `internal/trustfabric`, `internal/service`) untouched. No accepted predecessor contract modified. Zero product-line changes in the F18-5 integration test infrastructure (`9d370b0`) and no change to these packages in the corrective commit (`e41f5ad`).

*End of F18-5-D2.*
