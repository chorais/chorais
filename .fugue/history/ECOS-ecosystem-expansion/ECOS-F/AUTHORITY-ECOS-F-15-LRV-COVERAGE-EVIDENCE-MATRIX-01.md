# AUTHORITY-ECOS-F-15-LRV-COVERAGE-EVIDENCE-MATRIX-01

AUTHORITY REQUEST
LRV-COVERAGE-EVIDENCE-MATRIX-01

The Authority requests that Zed produce an additional matrix, separate from RTM-1..6, intended to become the definitive evidential-lineage reference for all future documentation generation.

Purpose

For every substantive claim about Lattice, answer:

Where did this come from?

Where is it explained?

Where is it implemented?

Where is it demonstrated?

Where is it tested?

Where is it accepted?

Deliverable
CEM-1
Coverage Evidence Matrix

One row per capability/claim.

Required columns:

Area	Description
Capability / Claim	Human-readable statement
Origin	Design concern, interview question, ADR, shared-understanding item
Design Source	ADR, design note, concern record
Code Location	Primary implementation area
Runtime Surface	Journal / replay / governance surface
Demonstration Example	Canonical example(s)
Test Evidence	Harness / scenario / verification pack
Acceptance Act	Disposition proving it
Traceability Path	RTM reference
Coverage Status	Fully / Partial / Future
Required Source Categories

The matrix shall explicitly attempt to connect capabilities to:

ADRs

Design Documentation

Design Concerns

Interview Questions

Shared Understanding Documents

Runtime Contracts

Harnesses

Examples

Verification Packs

Acceptance Acts


where available.

Special Requirement

Every row should permit a future agent to answer:

Why do we believe this capability exists?


without reviewing programme history.

Deliverables
CEM-D1

Coverage Evidence Matrix

CEM-D2

Lineage Gaps Report

Identify any capability lacking:

Origin

Code

Demonstration

Verification

Acceptance


traceability.

CEM-D3

Documentation Generation Readiness Assessment

Determine whether future agents could reliably generate:

User Documentation

Developer Documentation

Governance Documentation

Architecture Documentation


from the matrix alone.

Authority Intent

This matrix is expected to become the primary evidence-index for:

S13

Future Documentation

Future Agent Generation

Future Workstreams

Future Reviews


and should therefore favour:

Evidence Traceability

Lineage

Auditability


over narrative description. It is intended to be the definitive bridge between design intent, implementation reality, programme evidence and accepted capability.
