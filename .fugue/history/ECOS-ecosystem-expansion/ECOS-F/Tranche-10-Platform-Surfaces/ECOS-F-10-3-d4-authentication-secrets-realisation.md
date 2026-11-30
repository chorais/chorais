# ECOS-F:10:3 — D-4 Authentication & Secrets Realisation (PS-3/PS-4)

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:3 · Deliverable: D-4
Executor: Fugue · Status: REALISED · Verified (build, vet, uncached tests, REGENERATION GATE PASS)

## 1. Scope

Realises the ratified Authentication & Secrets Specification (ECOS-F-10-2-d4) — surfaces PS-3 and PS-4, requirements AUTH-1..AUTH-9 and SEC-1..SEC-9 — in `lattice/internal/platform/authsecrets.go`. The cornerstones PB-2 (secrets never create trust) and PB-3 (authentication ≠ identity) receive priority treatment throughout; PB-4 (administrative access never invalidates governance) governs the gate.

## 2. Authentication Realisation Map (PS-3)

| Requirement | Realised by | Posture |
|---|---|---|
| AUTH-1 | `Authorize` — the OC-1 role authentication gate: authenticated role legitimacy for an administrative action in the closed catalogue A-1..A-14; failure is fail-closed and typed (`ClassUnknownAction`, `ClassUnauthenticated`, `ClassRoleMismatch`); no fallback, anonymous or degraded operational mode exists | binding gate |
| AUTH-2 | `Role` (RoleNone/RoleDeploy/RoleConfig/RoleOps) — platform-plane, instance-scoped legitimacy only; answers "is this a legitimate operator?"; confers no capability authority, creates no trust, produces no governance effect (PB-3, PB-4, OB-3) | legitimacy only |
| AUTH-3 | `Authorize` refusal paths — unauthenticated action is impossible, not merely denied (RoleNone zero value is refused by every gate); role mismatch names the required role | typed fail-closed |
| AUTH-4 | structurally absent — no artefact is a trust input or trust evaluator (X-7); PB-2 governs the surface | cornerstone |
| AUTH-5 | `AuthDecision`/`AuditRecord` — decisions are audit-recorded without credential material; the Role is not a credential and is not persisted as one | no credential persistence |
| AUTH-6 | structurally absent — every artefact is platform-plane and instance-scoped; none carries portable, attested or cross-estate identity semantics | no identity |
| AUTH-7 | `FacetSplitFinding` — any authentication requirement that cannot be satisfied without identity semantics is routed to Authority review as a finding (OB-4); never implemented. Classification is not realisation; routing is not approval (F12-A handoff-note posture) | F10-R-3 response |
| AUTH-8 | `actionRole` closed map — exactly one required role per action; actions outside the catalogue are typed-refused, never improvised | closed catalogue |
| AUTH-9 | `AuthDecision` — every decision, grant or refusal, is audit-recorded (OPS-9; OC-7) | full-decision audit |

## 3. Secrets Realisation Map (PS-4)

| Requirement | Realised by | Posture |
|---|---|---|
| SEC-1 | `SecretMaterial` doctrine — "Secrets protect operation. Secrets do not create trust." (PB-2) | cornerstone |
| SEC-2 | `NewSecretMaterial`/`ProvisionSecret` — provisioning logic performs no evaluation: it admits material to the operational plane only; no accept/reject, score or admissibility-like determination (A-9 under OP-DEPLOY) | no evaluation |
| SEC-3 | `RotateSecret` — rotation/revocation change operator access only; they mutate no governance, capability or evidence state (A-10 under OP-DEPLOY) | access-only mutation |
| SEC-4 | `ProvisionSecret`/`RotateSecret` — absence-of-persistence: material never enters estate state and never enters any record; the receipt's own detail states the posture (`SEC-4/OC-4`) | structural absence |
| SEC-5 | `SecretMaterial.Redacted` (`[REDACTED:PB-2/SEC-5]`), `SecretReceipt`, `AuditString` (operations.go) — secret-bearing fields are typed as redacted; the value is never rendered on any surface | redaction discipline |
| SEC-6 | provisioning performs no evaluation (SEC-2 posture, distinct requirement) | admission only |
| SEC-7 | `SecretMaterial.Fingerprint` — hard refusal (`ClassSecretMaterial`): a digest of a secret is still a secret-derived artefact and is excluded from every record (X-3) | refusal, not omission |
| SEC-8 | `SecretReceipt` — operational-plane record of the provisioning act naming the handle and redaction token only (O-4 class posture; SP-4 marker; PB-11) | redacted receipt |
| SEC-9 | `SecretMaterial.Value` is unexported with no accessor on any record or digest path; material is in-memory and ephemeral by default | ephemeral |

## 4. Verification Evidence

- `TestAuthenticationGateCatalogue` — the full A-1..A-14 closed catalogue: correct-role acceptance, unauthenticated refusal, role-mismatch refusal, unknown-action refusal, audit decisions recorded (AUTH-1/2/3/8/9; OC-1; PB-4).
- `TestSecretsProvisioningRedactionAndAbsenceOfPersistence` — provisioning and rotation under OP-DEPLOY produce redacted receipts; a corpus scan across all record serialisations confirms the secret value is provably absent from every record (SEC-2/3/4/5/8/9; PB-2; OC-4); fingerprinting refused (SEC-7).
- `TestFacetSplitRouting` — identity-requiring authentication requirements route to Authority review as findings, never implement (AUTH-7; OB-4; F10-R-3).
- All pass under uncached `go test ./...`; REGENERATION GATE PASS.

## 5. Boundary Preservation

No identity semantics exist anywhere on the surface (PB-3/AUTH-6); no trust semantics exist (PB-2/SEC-1/AUTH-4/X-7); no credential material persists in any record (AUTH-5/SEC-4/X-3); the gate creates no governance effect (PB-4/OB-3); no secret projection can reach a fingerprint path (`fingerprintValue` is reachable only for schema-screened non-secret values, CFG-7/CFG-16).
