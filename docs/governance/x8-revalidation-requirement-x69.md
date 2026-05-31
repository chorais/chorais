# X.8 Re-Validation Requirement (Introduced by X.6.9)

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Version: X.6.9
Date: 2026-04-13
Status: Mandatory Requirement

## Requirement

At the end of X.8, all X.6 artifacts must be re-validated.

## Required Re-Validation Scope
- architecture diagrams
- governance policies
- metadata schemas
- invariants
- ADRs
- extension points
- golden tests

## Required Deliverables at End of X.8
- X.8 conformance report
- X.8 drift analysis report
- X.9 remediation tickets if drift is detected
- updated diagrams and policies when implementation changed

## Enforcement
- golden tests are required to run and pass
- CI must fail on drift
- unresolved drift must block progression to governance tooling closure
