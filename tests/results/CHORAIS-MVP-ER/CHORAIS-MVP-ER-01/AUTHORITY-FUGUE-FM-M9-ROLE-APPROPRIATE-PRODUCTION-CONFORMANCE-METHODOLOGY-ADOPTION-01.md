# Instrument 2: FM-M9 Methodology Ratification

AUTHORITY-FUGUE-FM-M9-ROLE-APPROPRIATE-PRODUCTION-CONFORMANCE-METHODOLOGY-ADOPTION-01

Authority: figurativelycthulhu
Classification: Standing Fugue methodology adoption
Status: DRAFT FOR AUTHORITY ISSUE

## 1. Adoption determination

FM-M9 is adopted as the proposed permanent methodology designation, subject to verification that the designation does not conflict with an existing Fugue methodology identifier.

The completed MVP-R1-FM9-METHODOLOGY-ASSESSMENT-01.md recommends ADOPT WITH MODIFICATIONS, including prospective application, programme-specific interface mapping and explicit successor ownership for deferred capabilities.

If FM-M9 is already assigned, Zed SHALL stop the numbering change and return the smallest designation correction. The substantive methodology may remain accepted without overwriting an existing instrument.

## 2. Standing principle

A tranche SHALL NOT claim a capability as fully delivered solely because unit, integration, golden, dark, mock or component tests pass, where an authorised user would reasonably expect to exercise that capability through a production interface.

Production conformance SHALL be evaluated against the intended user, authorised interface, deployment environment and applicable security and governance constraints.

No Executor may automatically expose functionality merely to satisfy production-conformance acceptance.

## 3. Role-appropriate interfaces

The production surface SHALL be determined per programme.

Examples include:

- End users: Web, desktop, mobile or CLI.
- Developers: SDK, API, CLI or IDE.
- Administrators: Governed administration interfaces.
- Operators: Operational consoles and authorised automation.
- Services: Authenticated APIs and event contracts.
- Internal subsystems: Accepted internal production consumers.

FM-M9 does not require every capability to have a CLI.

## 4. Security and governance override

Production exposure SHALL NOT be required where it would:

- Weaken governance admission.
- Bypass authentication or authorisation.
- Introduce a security vulnerability.
- Expose privileged internal functionality.
- Violate platform security constraints.
- Enable prohibited execution.
- Breach a standing pause.
- Expose test-only negative-path functionality.

Every exception SHALL have an explicit reason, supporting evidence, responsible owner and Authority disposition.

## 5. In-tranche remediation

A dedicated workstream MAY resolve the restriction preventing production exposure.

However:

- The restriction must be identified.
- The remediation must be authorised.
- The required controls must be implemented.
- Security and governance must be verified.
- Production acceptance must be demonstrated.
- The Authority must accept the resulting exposure.

Remediation does not automatically grant permission to expose functionality.

## 6. Downstream dependencies

An accepted downstream-dependency exception SHALL identify:

- Capability.
- Missing prerequisite.
- Successor workstream or tranche.
- Responsible owner.
- Required successor acceptance.
- Review trigger.
- Current production-conformance classification.
- Authority approval.

A deferred capability SHALL NOT be described as already production-conformant.

## 7. Mandatory tranche-completion controls

The existing Part II populations are adopted:

- TRANCHE-PROD01..PROD16: Sixteen acceptance gates.
- PC-1..PC-6: Production-conformance classifications.
- TP-D01..D10: Ten completion deliverables.
- FM9-01..05: Five role-appropriate assessment questions.
- E1..E9: Evidence classifications.

These remain applicable at tranche completion, not automatically at every milestone.

## 8. Golden and dark tests

Golden and dark tests remain valid and important.

However:

- Golden tests do not automatically prove user reachability.
- Dark tests do not require prohibited functionality to be exposed.
- Mock tests do not prove production-provider execution.
- Component tests do not prove end-user invocation.
- Test-only functionality may remain intentionally unexposed.

Some tests must remain tests.

## 9. Prospective adoption

FM-M9 SHALL apply prospectively.

Previously closed workstreams SHALL NOT be retrospectively reclassified.

For CHORAIS-MVP-ER-01, the accepted MVP-PROD audit becomes the starting tranche production-conformance inventory.

## 10. Methodology recording

Zed SHALL:

- Verify the FM-M9 designation.
- Record the methodology instrument.
- Add FM-M9 to the authoritative Fugue methodology index.
- Preserve FM-M7 execution semantics.
- Add the tranche-completion evidence template.
- Record exception and successor-dependency requirements.
- Avoid changing existing milestone acceptance retrospectively.
- Return methodology-adoption evidence.

No production feature implementation is authorised by FM-M9 adoption.

## Authority determinations

- FM9-D-1: Role-appropriate production conformance is ADOPTED.
- FM9-D-2: FM-M9 designation is CONDITIONALLY APPROVED.
- FM9-D-3: No automatic exposure is authorised.
- FM9-D-4: Security and governance take precedence.
- FM9-D-5: Downstream exceptions require explicit successor acceptance.
- FM9-D-6: Golden/dark tests retain their proper evidentiary role.
- FM9-D-7: Application is prospective.
- FM9-D-8: FM-M7 remains unchanged.
- FM9-D-9: No remote push or publication is authorised.

Disposition: ADOPT FM-M9 ROLE-APPROPRIATE PRODUCTION-CONFORMANCE METHODOLOGY, SUBJECT TO DESIGNATION VERIFICATION.
