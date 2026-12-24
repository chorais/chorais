# DIRECTION RECORDED VERBATIM — 01

- **Instrument:** AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01
- **Parent:** AUTHORITY-ECOS-F-18-OPENING-01 — **Status:** ISSUED / BINDING DESIGN DIRECTION
- **Recorded as delivered by the Authority** (figurativelycthulhu) in the ECOS-F:18 Consolidated Authority Issuance Package (Instrument 5 of 5), 2026-12-24.
- **Receipt determination:** VERBATIM COPY / NO EDITORIAL CHANGE / NO PARAPHRASE.

---

INSTRUMENT 5
Minimum Secure-Service Contract Outline

Instrument: AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01

Parent: AUTHORITY-ECOS-F-18-OPENING-01
Status: ISSUED / BINDING DESIGN DIRECTION

1. Purpose

Establish the minimum security contract required before P5-R may implement network service exposure.

This is a design deliverable.

It does not authorise network service implementation.

2. Mandatory contract sections
MSS-01: Service and principal identity

Define:

Service identity.
Client identity.
Principal identity.
Credential ownership.
Identity lifecycle.
Trust boundary.
MSS-02: Authentication

Define:

Accepted authentication mechanisms.
Credential verification.
Expiry and revocation.
Failure handling.
Authentication assurance.
MSS-03: Authorisation

Define:

Governance-evaluated permissions.
Resource and operation scopes.
Role and delegation evaluation.
Default-deny behaviour.
Refusal precedence.
MSS-04: Credential and secret handling

Define:

Secret storage.
Rotation.
Revocation.
Disclosure controls.
Audit requirements.
MSS-05: Request and response security

Define:

Supported operations.
Input validation.
Versioning.
Error disclosure.
Transport security.
Resource limits.
MSS-06: Provenance and audit

Define:

Authenticated principal.
Acting principal.
Service identity.
Governance decision.
Source attribution.
Audit retention boundaries.
MSS-07: Delegation

Define:

Direct versus delegated execution.
Delegation scope.
Chain validation.
Expiry.
Revocation.
Authority intersection.
MSS-08: Failure and recovery

Define:

Authentication failure.
Authorisation refusal.
Credential revocation.
Service interruption.
Uncertain external outcomes.
No blind retries.
MSS-09: Compatibility

Define:

API versions.
Credential compatibility.
Client/server negotiation.
Deprecation policy.
Migration requirements.
MSS-10: Acceptance evidence

Specify mandatory golden, dark, integration and regression tests.

Include:

Valid and invalid authentication.
Allowed and denied operations.
Expired/revoked credentials.
Delegation escalation attempts.
Secret-disclosure checks.
Service restart.
Provenance preservation.
Real client/service integration.
3. Acceptance rule

The minimum secure-service contract may be accepted only when:

All MSS-01 through MSS-10 are specified.
The identity, authentication and authorisation boundaries are coherent.
Governance refusal remains authoritative.
No credential material can enter knowledge storage.
Revocation and expiry semantics are explicit.
The contract is compatible with WS-S and WS-I.
Required tests are specified.
No protected-surface change is assumed without authority.

P5-R implementation remains NOT RELEASED until this contract receives separate Authority acceptance.

F18-0 Required Deliverables

Zed shall produce:

Deliverable	Content
F18-D1	Opening baseline and governance verification
F18-D2	F:18 charter and workstream map
F18-D3	WS-S architecture and Security Addendum reconciliation
F18-D4	P5-R design and minimum secure-service contract
F18-D5	WS-I ADR, taxonomy and interoperability design
F18-D6	F18-X integrated acceptance specification
F18-D7	Inherited obligations and decision register
F18-D8	Bounded implementation milestone proposals
F18-D9	Complete 26-gate checklist, preservation and recording evidence

Execution instructions

Zed shall:

Record all five instruments verbatim under their official identities.
Verify the F:17 closure baseline.
Open ECOS-F:18 through Fugue.
Execute F18-0 design and planning.
Complete all 26 opening gates.
Produce F18-D1 through D9.
Preserve all inherited concerns and standing pauses.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN / AMBER / RED.
STOP at Authority review.

Final Authority Disposition

ECOS-F:18: OPENING ISSUED.

F18-0 DESIGN: AUTHORISED.

WS-S / P5-R / WS-I: DESIGN RELEASED.

F18-X: MANDATORY INTEGRATION ACCEPTANCE.

26 OPENING GATES: BINDING.

MINIMUM SECURE-SERVICE CONTRACT: REQUIRED.

F18-1 THROUGH F18-5: NOT RELEASED.

ECOS-G: NOT OPENED / NOT CHARTERED.

No product implementation, protected-surface change, security-policy mutation or successor activation is authorised.

Signed: figurativelycthulhu

---

*End of Instrument 5 verbatim recording (including the consolidated package's F18-0 deliverables list, execution instructions and final disposition).*
