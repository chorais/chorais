# F18-2-D5 — Trust Evaluation and Attestation Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-2.4 (trust evaluation, attestation and revocation)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Trust records and kinds (F18-2-D)

`TrustRecord` (`internal/trustfabric/trust.go`) carries the closed kind set from the accepted F18-0 Trust Fabric architecture: `TrustKindService`, `TrustKindSystem`, `TrustKindExchange`, `TrustKindLattice` (Lattice-to-Lattice), `TrustKindProvider`. Each record binds a subject to an issuer, optionally references a `TrustPolicy`, and carries `RequiresAttestation`, active/revoked status, issuance/expiry/revocation with actor attribution. Records persist under `<trust-root>/trust/` (class `AT-TRUST`) with restrictive permissions.

- **Establishment — `EstablishTrust`:** closed kind set enforced (unknown kind refused — TRUST-02 posture); subject/issuer identity validation; mandatory future expiry; policy binding validated when declared; audit-attributed.
- **Expiry (TRUST-03):** expired trust refuses at evaluation.
- **Revocation (TRUST-04):** `RevokeTrust` is terminal with actor attribution; revoked trust refuses at evaluation; revocation is audit-attributed.

## 2. Attestations

`AttestationRecord` (class `AT-ATTESTATION`) binds an attestor's statement about a subject with mandatory expiry and governed revocation:

- `EstablishAttestation` validates subject, attestor, statement and expiry; refuses malformed material.
- `RevokeAttestation` is terminal with actor attribution (shared `revokePreconditions` with trust revocation).
- `EvaluateTrust` consults attestations when the bound policy `RequiresAttestation`: a valid, unexpired, unrevoked attestation satisfies the component; a missing, invalid, expired or revoked attestation refuses that component (TRUST-05, TRUST-06).

## 3. Trust policies

`CreateTrustPolicy(TrustPolicyOptions)` records whether a policy class requires attestation (class `AT-TRUST-POLICY`). Policies are the configurable predicate of the attestation component; the policy set is closed and validated at trust establishment.

## 4. The trust decision contract — `EvaluateTrust`

`EvaluateTrust(TrustRequest) → TrustDecision` returns an attributable, explainable decision. **It is never a single unqualified Boolean.** The decision carries an overall outcome (`TrustPermitted` / `TrustRefused`) plus five independently explained components, each with outcome and detail:

| Component | Meaning |
|---|---|
| `IdentityEstablished` | The subject identity exists and is established |
| `CredentialVerified` | The presented credential was verified (caller-asserted, recorded, not fabricated) |
| `AttestationEvaluated` | Attestation evaluated against the bound policy (or not required) |
| `AuthorityEvaluated` | Governance evaluated the requested authority (`GovernancePermitted` is recorded, never assumed) |
| `DelegationValidated` | The referenced delegation, where applicable, validated |

Behaviour rules verified by tests:

- **Governance refusal precedence (TRUST-07):** a governance refusal (`GovernancePermitted = false`) yields an overall refusal regardless of trust, attestation or identity state — trust never overrides governance.
- **Fail closed (SEC2-08):** missing trust record, missing policy, missing attestation-when-required and missing delegation-when-referenced each refuse the affected component with a typed reason; unknown trust sources refuse outright (TRUST-02).
- **Refusal is a valid outcome, not an error:** `EvaluateTrust` returns `(TrustDecision, nil)` with `Overall = TrustRefused` and per-component reasons — refusals are first-class attributable results, and the reasons are explanatory, never secret-bearing (TRUST-08).

## 5. Secret exclusion

Trust records, attestation statements, policies, decisions and the audit stream carry attribution and reasons only. The fixed-struct audit record (`TrustAuditEvent`) has no field that accepts secret material; attestation statements are declarations about identity, not credentials. Verified by TRUST-08 and SEC2-06 (no secret material in any trust-storage surface, no FA-* knowledge or ID-* identity class ever enters the trust store).

## 6. Test evidence (`internal/trustfabric/trust_test.go`)

| Case | Result | Evidence |
|---|---|---|
| TRUST-01 Valid trust decision attributable | PASS | `TestTRUST01ValidTrustDecisionAttributable` |
| TRUST-02 Unknown trust source refused | PASS | `TestTRUST02UnknownTrustSourceRefused` |
| TRUST-03 Expired trust refused | PASS | `TestTRUST03ExpiredTrustRefused` |
| TRUST-04 Revoked trust refused | PASS | `TestTRUST04RevokedTrustRefused` |
| TRUST-05 Valid attestation accepted | PASS | `TestTRUST05ValidAttestationAccepted` |
| TRUST-06 Invalid attestation refused | PASS | `TestTRUST06InvalidAttestationRefused` |
| TRUST-07 Governance refusal overrides trust | PASS | `TestTRUST07GovernanceRefusalOverridesTrust` |
| TRUST-08 Secrets excluded from trust evidence | PASS | `TestTRUST08SecretsExcludedFromTrustEvidence` |

8/8 PASS. Command of record: `GOPROXY=off go test ./internal/trustfabric -run 'TestTRUST' -v`.
