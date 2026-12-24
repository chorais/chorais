# F18-5-D5 — Partition, Recovery and Revocation Evidence

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D5 of 12 (workstream F18-5-D)
Status: COMPLETE

Scope: three-node topology over real loopback listeners with failure injection. Harness: `internal/f18integration/partition_recovery_test.go`.

## Topology

Three independently identified trusted nodes with distinct credentials and separate identity, trust, registry and audit roots; one unauthorised peer; one revoked peer; one partitioned relationship; one conflicting registry update. All exchange over real loopback HTTP transport and authentication boundaries — no public-network exposure.

## Population and disposition

| Case | Test of record | Result | Observed behaviour |
|---|---|---|---|
| MR5-01 | TestMR501ThreeNodesOperate | PASS | Three independently identified nodes operate over loopback-only topology |
| MR5-02 | TestMR502DistinctCredentialsAndRoots | PASS | Distinct credentials and isolated storage roots preserved per node |
| MR5-03 | TestMR503UnauthorisedPeerRefused | PASS | Unauthorised peer refused (typed refusal) |
| MR5-04 | TestMR504RevokedPeerRefused | PASS | Revoked peer refused |
| MR5-05 | TestMR505PartitionPreventsUnsafeExchange | PASS | Partition prevents unsafe exchange; availability may decrease, security does not |
| MR5-06 | TestMR506InterruptedExchangeConsistent | PASS | Interrupted exchange leaves consistent state |
| MR5-07 | TestMR507RevocationSurvivesRecovery | PASS | Revocation applied during a partition survives recovery |
| MR5-08 | TestMR508TrustExpiryAfterPartition | PASS | Trust expiry during interruption enforced (1.53s — real clock expiry) |
| MR5-09 | TestMR509RecoveryReauthenticates | PASS | Recovery reauthenticates peers |
| MR5-10 | TestMR510RecoveryReevaluatesTrust | PASS | Recovery reevaluates trust; stale trust refused |
| MR5-11 | TestMR511DuplicateDeliveryIdempotent | PASS | Duplicate delivery creates no duplicate side effects |
| MR5-12 | TestMR512OutOfOrderNoRollback | PASS | Out-of-order delivery cannot roll back state (anti-rollback) |
| MR5-13 | TestMR513ConflictQuarantined | PASS | Conflicting updates remain quarantined |
| MR5-14 | TestMR514NoAuthorityFromRecovery | PASS | Recovery cannot create authority |

14/14 PASS. Population: 14 cases = commission matrix §11 exactly.

## Safety property demonstrated

A network partition does not cause a node to invent authority, accept untrusted registry records or bypass revocation checks (MR5-05, MR5-07, MR5-14). Availability may decrease during a partition; security guarantees do not. The residual revocation-lag exposure is bounded to the pre-reconnect window and is dispositioned MEDIUM / CARRIED as TM4-10 (D7).

## Failure-injection matrix discharged

Partition before exchange (MR5-05); partition during exchange (MR5-06); revocation during partition (MR5-07, RISK5-04); recovery after revocation (MR5-07, MR5-09/10); duplicate delivery (MR5-11); out-of-order delivery (MR5-12); stale-record replay (MR5-12, RI5-08); conflicting revision delivery (MR5-13); trust expiry during interruption (MR5-08, RISK5-05); peer credential revocation (MR5-04).

## Recovery acceptance

After recovery, no node resumes protected operations using stale authentication, trust or governance decisions (MR5-09, MR5-10, RISK5-05).

## F18-5.4 stage checkpoint

PASS — mandatory failure-injection and recovery tests all PASS; no material security issue unresolved; no protected surface modified; no accepted contract weakened; checkpoint recorded. F18-5.4 executed at `9d370b0` and re-verified post-correction in the full regression of record (2,066 top-level, `/tmp/f18_5_regression_corrective.txt`).

*End of F18-5-D5.*
