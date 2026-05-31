# X.8.4.0 - Tranche Framing: Security Gate Enforcement

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Define authoritative, deterministic, posture-aligned enforcement of all security gates across loader discovery, provider/persona/pipe binding, scena execution, and federated execution.

---

## 1. Purpose of the X.8.4 Tranche

X.8.4 activates authoritative security enforcement across the entire runtime and registry surfaces.

This tranche transitions the system from:

- Security-aware to Security-enforced
- Advisory warnings to Deterministic blocking
- Procedural checks to Canonical evaluator-driven gates
- Local trust heuristics to Canonical trust posture
- Soft federation boundaries to Hard trust boundaries

X.8.4 is the first tranche where security posture becomes a runtime gating mechanism, not a metadata hint.

---

## 2. Why X.8.4 Exists

Security drift is one of the highest-risk governance failures in any orchestration system.

Before X.8.4, the system:

- allowed untrusted providers to load with warnings,
- allowed guest personas to run with soft gating,
- allowed pipes with unknown trust provenance,
- allowed federated nodes without strict trust validation,
- allowed ambiguous trust boundaries,
- allowed inconsistent loader discovery behavior.

X.8.4 eliminates all of this.

After X.8.4:

- untrusted -> BLOCK
- guest -> WARN (strictly controlled)
- trusted -> ACCEPT
- unknown trust -> FAIL_CLOSED
- federated trust mismatch -> BLOCK
- loader discovery violations -> BLOCK
- provider/persona/pipe trust mismatch -> BLOCK

This tranche is the security hardening of the entire system.

---

## 3. Tranche Mission

The mission of X.8.4 is to:

> Define and enforce the canonical security posture across registry loading, scena execution, evaluator invocation, federated execution, and replay sealing.

This includes:

### 3.1 Loader Discovery Security Gate

- authoritative enforcement of trust boundaries during registry loading
- no untrusted sources
- no ambiguous trust provenance
- no silent acceptance of unknown loaders

### 3.2 Provider/Persona/Pipe Trust Enforcement

- trust posture validation
- trust boundary enforcement
- deterministic trust classification
- trust provenance validation

### 3.3 Runtime Security Posture Enforcement

- security posture integrated into runtime metadata/context
- security posture enforced by evaluators
- security posture included in envelope hashing and sealing

### 3.4 Federated Security Enforcement

- federated trust validation
- federated node allowlist enforcement
- federated routing trust enforcement
- federated provenance validation

### 3.5 Replay Security Enforcement

- replay must validate trust posture
- replay must validate security provenance
- replay divergence -> BLOCK

---

## 4. Tranche Boundaries

### 4.1 In-scope

- loader discovery security enforcement
- provider/persona/pipe trust enforcement
- runtime security posture model
- federated security enforcement
- replay security enforcement
- security evaluator authoritative mode
- security provenance model
- security diagnostics model
- security determinism model

### 4.2 Out-of-scope

- governance posture (X.8.5)
- precedence authoritative mode (X.8.6)
- shim lifecycle escalation (X.8.7)
- federation enforcement (non-security aspects) (X.8.8)
- behavioral matrix runner (X.8.9)
- replay contract integration (X.8.10)
- golden regeneration (X.8.11)

---

## 5. Tranche Structure

The X.8.4 tranche will consist of the following major tickets:

### X.8.4.1 - Loader Discovery Security Gate (Authoritative Mode)

Define authoritative enforcement of loader trust boundaries.

### X.8.4.2 - Provider/Persona/Pipe Trust Classification and Enforcement

Define canonical trust classification and enforcement rules.

### X.8.4.3 - Security Posture Model (Authoritative Mode)

Define the authoritative security posture used during execution.

### X.8.4.4 - Runtime Security Enforcement

Integrate security posture into runtime metadata/context and evaluator pipeline.

### X.8.4.5 - Federated Security Enforcement

Define trust boundaries for federated execution.

### X.8.4.6 - Security Provenance Model

Define canonical provenance for all security-relevant operations.

### X.8.4.7 - Security Diagnostics Model

Define canonical diagnostics for security violations.

### X.8.4.8 - Security Determinism Model

Define deterministic behavior for all security enforcement paths.

### X.8.4.9 - Security Replay Enforcement

Define replay-time validation of security posture, trust, and provenance.

### X.8.4.10 - Tranche Closure and Governance Validation

Formal closure of the X.8.4 tranche.

---

## 6. Governance Expectations

Governance expects X.8.4 to:

- eliminate all silent trust violations,
- eliminate all ambiguous trust boundaries,
- eliminate all untrusted loader acceptance,
- eliminate all untrusted provider/persona/pipe acceptance,
- enforce federated trust boundaries deterministically,
- enforce security posture deterministically,
- integrate security posture into envelope sealing,
- ensure replay validates all security surfaces.

This tranche is a security-governance tranche, not a runtime-only tranche.

---

## 7. Acceptance Criteria

The X.8.4 tranche is complete when:

1. Loader discovery security gate is authoritative.
2. Provider/persona/pipe trust enforcement is authoritative.
3. Security posture model is authoritative.
4. Runtime security enforcement is complete.
5. Federated security enforcement is complete.
6. Security provenance model is complete.
7. Security diagnostics model is complete.
8. Security determinism model is complete.
9. Security replay enforcement is complete.
10. Governance signs off on the tranche.
11. The tranche closure document is placed in:
   /docs/specs/security/X.8.4.tranche-closure.md
