# F18-4 TEST MATRIX — RECORDED VERBATIM (2026-12-24)

Record of: Authority Instrument 4 **AUTHORITY-ECOS-F-18-F18-4-TEST-MATRIX-01** (ISSUED / BINDING / OPERATIVE), received this session in the "ECOS-F:18 Authority Package — F18-3 GREEN Acceptance and F18-4 Direct Implementation Release" and transcribed below verbatim and complete. Companion recordings in this directory: Instrument 2 (commission), Instrument 3 (acceptance checklist), Instrument 5 (security and failure acceptance).

---

# INSTRUMENT 4 — AUTHORITY-ECOS-F-18-F18-4-TEST-MATRIX-01 (VERBATIM)

INSTRUMENT 4
AUTHORITY-ECOS-F-18-F18-4-TEST-MATRIX-01

Status: ISSUED / BINDING / OPERATIVE

14. Registry lifecycle tests
Test	Expected result
REG4-01	Valid governed publication succeeds
REG4-02	Unauthorised publication refused
REG4-03	Invalid record integrity refused
REG4-04	Expired record excluded from active resolution
REG4-05	Revoked record excluded from active resolution
REG4-06	Unknown publisher refused
REG4-07	Duplicate publication handled deterministically
REG4-08	Registry provenance preserved
REG4-09	Discovery cannot grant execution authority
REG4-10	Secret-bearing registry fields rejected
15. Synchronisation tests
Test	Expected result
SYNC-01	Authenticated peer synchronisation succeeds
SYNC-02	Unauthenticated peer refused
SYNC-03	Invalid update integrity refused
SYNC-04	Duplicate update idempotent
SYNC-05	Stale revision rejected
SYNC-06	Conflicting revisions detected
SYNC-07	Unresolved conflict excluded from active resolution
SYNC-08	Revocation propagates
SYNC-09	Old revision cannot resurrect revoked record
SYNC-10	Interrupted synchronisation recovers safely
16. Mesh establishment tests
Test	Expected result
MESH-01	Three independently identified nodes enrol
MESH-02	Distinct node credentials verified
MESH-03	Valid peer trust established
MESH-04	Unknown peer refused
MESH-05	Revoked peer refused
MESH-06	Expired trust refused
MESH-07	Node discovery succeeds under trust policy
MESH-08	Real-boundary registry exchange succeeds
MESH-09	Node withdrawal removes active discoverability
MESH-10	No public-network exposure occurs
17. Distributed authority tests
Test	Expected result
AUTH4-01	Valid cross-node delegated operation succeeds
AUTH4-02	Missing delegation refused
AUTH4-03	Expired delegation refused
AUTH4-04	Revoked delegation refused
AUTH4-05	Invalid delegation chain refused
AUTH4-06	Scope escalation refused
AUTH4-07	Remote registry entry cannot grant local authority
AUTH4-08	Local governance refusal overrides trust
AUTH4-09	Service credential cannot impersonate user
AUTH4-10	Complete cross-node attribution preserved
18. Failure and recovery tests
Test	Expected result
FAIL4-01	Partition prevents unsafe synchronisation
FAIL4-02	Recovery reauthenticates peer
FAIL4-03	Recovery reevaluates trust
FAIL4-04	Duplicate messages do not duplicate effects
FAIL4-05	Out-of-order updates cannot roll back state
FAIL4-06	Stale record rejected after reconnection
FAIL4-07	Revocation survives partition and recovery
FAIL4-08	Conflicting updates remain safely quarantined
FAIL4-09	Interrupted exchange leaves consistent local state
FAIL4-10	No authority invented during recovery
19. Security and regression tests
Test	Expected result
SEC4-01	Registry, audit and replay exclude secrets
SEC4-02	Trust and credential revocation fail closed
SEC4-03	Cross-node identity spoofing refused
SEC4-04	Malformed peer messages fail safely
SEC4-05	Resource limits prevent unbounded exchange
SEC4-06	No test-only security bypass
REGRESS4-01	F18-1 identity regression preserved
REGRESS4-02	F18-2 Trust Fabric regression preserved
REGRESS4-03	F18-3 secure-service regression preserved
REGRESS4-04	CLI/CI-2 regression preserved
REGRESS4-05	Full Lattice regression attributed
REGRESS4-06	Protected surfaces, pauses and scratch preserved
Test matrix total
Population	Cases
REG4	10
SYNC	10
MESH	10
AUTH4	10
FAIL4	10
SEC4	6
REGRESS4	6
Total	62

All 62 cases require explicit evidence and disposition.

Security-negative tests must not be weakened to obtain GREEN.

---

RECORDING NOTE (executor, additive): transcribed verbatim and complete; nothing above modified. The Authority signature for this package appears once at the package disposition, recorded in the Instrument 2 file of this directory. The 62-case matrix binds disposition evidence at the F18-4 final return; the REGRESS4 population is evidence-based like the F18-3 REG3 population (full-regression and preservation evidence, not necessarily dedicated test functions), subject to the same no-invention/no-discard discipline and explicit per-case disposition.
