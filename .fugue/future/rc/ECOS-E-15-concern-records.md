# RC concern records — ECOS-E:15-derived

Filed by authority direction (figurativelycthulhu), 2026-11-06, into the RC
concern directory (`.fugue/future/rc/`).

**Source material:** ECOS-E:15 Findings Report (INV-E15-2, INV-E15-3,
INV-E15-4) and the associated supporting observations, as dispositioned by
the ECOS-E:15 Authority Disposition (Future Concern Routing Determination;
RC Programme Routing; RC Successor Ownership Determination). The disposition
directs that successor concern records be created beneath `.fugue/future/rc/`
during disposition execution, derived from those findings, and determines
that these concerns are appropriate successor work for RC and not for ECOS-E
or GOV.

**Record contract:** RC-E15 identifiers are consumption records, not
commissions. They are registered future concerns only: no RC concern below
is active, commissioned, scheduled or routed. ECOS-E identified the
concerns; RC owns future remediation (ECOS-E:15 disposition, RC Successor
Ownership Determination). Each record cites the E:15 deliverable and
finding it derives from. These records are disjoint from the ED-*
Reference-Conformance concerns registered in
[RC future consumption](future-concerns.md).

---

## RC-E15-1

| Field | Record |
|---|---|
| Concern ID | RC-E15-1 |
| Title | File-path Provider Carriage |
| Source | [ECOS-E:15 Findings Report INV-E15-2](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-15-FINDINGS-REPORT.md); [ECOS-E:15 Integration Verification Report](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-15-INTEGRATION-VERIFICATION-REPORT.md) |
| Status | Registered — not commissioned |
| Primary Category | RC (Operational Hardening) |
| Origin Finding | INV-E15-2 (ROUTED) |
| Description | `handle_cognition_file_run` (`cognition run <file>`) carries `--provider` as an execution parameter but constructs no provider transport: the file path silently executes the deterministic in-process path even when `--provider` is supplied, with no loud-resolution gate on this surface |
| Required Inputs | `chorais/cli/cognition_commands.py::handle_cognition_file_run` call path; loud-resolution gate pattern in `chorais/cli/provider_transport.py::build_cli_provider_transport`; M-S9 loud-resolution discipline |
| Constraints | Any remediation must honour loud resolution (no silent degradation) and preserve deterministic-path byte-identity when `--provider` is unset; no ADR reopening authorised (ECOS-E:15 disposition: ADR No Action ×5) |

## RC-E15-2

| Field | Record |
|---|---|
| Concern ID | RC-E15-2 |
| Title | Test Corpus Hardening & Cohesion |
| Source | [ECOS-E:15 Findings Report INV-E15-3](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-15-FINDINGS-REPORT.md); [ECOS-E:15 Unit Test Cohesion Report](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-15-UNIT-TEST-COHESION-REPORT.md) |
| Status | Registered — not commissioned |
| Primary Category | RC (Test Corpus Hardening / Test Cohesion) |
| Origin Finding | INV-E15-3 (RECORDED as implementation inventory) |
| Description | Test-corpus hygiene and cohesion hardening across the recorded inventory: dead tests (`assert True # Placeholder`, `tests/unit/cognition/memory/test_memory_compliance_tags.py:123`); weak/tautological assertions (trust-audit alignment test); import-time localhost probes (E:8A/8B tests — nondeterminism vector); fixture hygiene (`tmp_root()` mkdtemp leak in capability-runtime tests); replay-survivability sequence duplication (four independent copies — consolidation candidate); intra-file redundancy (`test_trust_audit_alignment.py`); naming hygiene ("fiass" misspelling in three test names); timing assertions in fastlane x13 (environment-sensitive) |
| Required Inputs | The named locations above; E:15 corpus review observations |
| Constraints | Remediation is test-corpus work only — no production behaviour change; the deterministic replay-survivability sequence itself is verified and must be preserved while de-duplicating its copies |

## RC-E15-3

| Field | Record |
|---|---|
| Concern ID | RC-E15-3 |
| Title | Harness Reliability & Tooling Hygiene |
| Source | [ECOS-E:15 Findings Report INV-E15-4](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-15-FINDINGS-REPORT.md); [ECOS-E:15 CLI & Harness Validation Report](../../history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-15-CLI-HARNESS-VALIDATION-REPORT.md) |
| Status | Registered — not commissioned |
| Primary Category | RC (Harness Reliability / Operational Tooling Hygiene) |
| Origin Finding | INV-E15-4 (ROUTED) |
| Description | Harness/tooling gaps: lint tool availability (`ruff` not installed in the project virtual environment — `make lint` inoperable there; the lint gate remains operable only where ruff is installed); canon-status regeneration (committed canon-status record stale ~57 days with commit and count drift — `scripts/generate_canon_status.py --verify-log` fails; `make canon-status` regeneration required before the next committing activity) |
| Required Inputs | `make lint` / `make canon-status` targets; `scripts/generate_canon_status.py --verify-log` output recorded at E:15 execution (commit mismatch, failure/error/total count drift, stale timestamp) |
| Constraints | Canon-status regeneration rewrites a committed governance record and must be performed as a deliberate recorded act, not silently; E:15 deliberately did not regenerate it (verification scope) |
