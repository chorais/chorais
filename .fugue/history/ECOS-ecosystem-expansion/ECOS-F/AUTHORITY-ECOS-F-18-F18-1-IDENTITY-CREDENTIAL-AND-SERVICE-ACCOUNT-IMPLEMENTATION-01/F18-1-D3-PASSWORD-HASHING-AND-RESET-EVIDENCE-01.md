# F18-1-D3 — Password Hashing and Reset Evidence

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-1.2 (password hashing, reset and credential lifecycle)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Algorithm and parameters (F18-1-B)

`internal/identity/password.go` implements **Argon2id** via `golang.org/x/crypto/argon2 v0.52.0` (module cache, `GOPROXY=off`) — the preferred approach ratified at F18-0 acceptance.

- **PHC string format** `$argon2id$v=19$m=<KiB>,t=<time>,p=<parallelism>$<salt>$<hash>` — self-describing, versioned, migration-compatible.
- **Versioned work factors**: `PasswordParams{MemoryKiB, TimeCost, Parallelism}` with `PasswordParamsVersion`; `DefaultPasswordParams` is the work-factor set of record. `weakerThan` compares parameter sets so a verifier produced below the current factors signals migration.
- **Unique salts**: a fresh 16-byte `crypto/rand` salt per hash — identical passwords never produce identical verifiers (PW-01; SEC-01/SEC-02).
- **Verification**: `VerifyPassword(password, encoded) (needsRehash bool, err error)` — constant-time comparison; `needsRehash=true` on successful verification under weaker factors (legacy-migration signal for governed re-hash, PW-04/PW-05).

## 2. Fail-closed refusal surface

`HashPassword` and `VerifyPassword` refuse with typed ET-1 on: unsupported algorithm/variant, unsupported version, malformed PHC material, unparsable parameters. No fallback to weaker algorithms; no silent acceptance of malformed material.

## 3. Password change and reset semantics

F18-1 implements reset at the **verifier of record** level, consistent with the identity-store model: a governed reset replaces the stored credential verifier with a freshly salted hash under the current versioned parameters. Consequences, all tested:

- The **previous password no longer verifies** against the new material (PW-04) — prior verifiers are invalidated by replacement, and any session/credential invalidation beyond the verifier follows the accepted reset policy as it is implemented in later slices (F18-2+ scope; no sessions exist in F18-1).
- **Legacy-hash migration**: a verifier under weaker factors still verifies but signals `needsRehash`, allowing governed re-hash without a flag-day (PW-04/PW-05).

## 4. Security restrictions — compliance

| Restriction | Status |
|---|---|
| No plaintext password storage | Yes — only PHC-encoded Argon2id verifiers persist |
| No reversible password encryption | Yes — Argon2id is one-way; nothing reverses |
| No password logging | Yes — passwords/verifiers never enter the audit stream or errors; audit struct has no secret-accepting field |
| No hard-coded recovery credentials | Yes — none exist in the package |
| No unauthorised reset bypass | Yes — reset is verifier replacement through the store of record; no bypass path is implemented |
| No automatic privilege restoration after reset | Yes — authentication yields an authority-free `AuthContext`; privileges remain governance-evaluated (GOV-01/GOV-02) |
| Unique cryptographically random salts | Yes — per-hash 16-byte `crypto/rand` |
| Versioned work factors + migration | Yes — PHC params + `weakerThan` + `needsRehash` |
| Risk-based expiry | Expiry is mandatory for credentials (F18-1-C); password risk-based expiry policy remains with the accepted lifecycle policy (noted for F18-2 destination) |

## 5. Test evidence (all PASS at `f3edf0e`)

| Case | Test | Demonstrates |
|---|---|---|
| PW-01 | `TestPW01IdenticalPasswordsProduceDifferentSaltedHashes` | Identical passwords → distinct verifiers |
| PW-02 | `TestPW02CorrectPasswordVerifies` | Correct password verifies |
| PW-03 | `TestPW03IncorrectPasswordFails` | Incorrect password fails closed |
| PW-04 | `TestPW04PasswordResetInvalidatesPreviousVerifier` | Reset invalidates previous verifier; needsRehash migration signal |
| PW-05 | `TestPW05HashParametersVersionedAndMigrationCompatible` | Versioned, migration-compatible parameters |

Test parameters use low work factors (`{8192 KiB, t=1, p=1}`) for speed; production defaults are the versioned `DefaultPasswordParams`. SEC-01/SEC-02 are satisfied by PW-01/PW-02/PW-05 without duplicated tests (crosswalk in D6).
