# ECOS-E-FC-001 — Future Concern Directive: Provider Configuration, Admissibility, and Configuration Ownership

*Authority content recorded verbatim 2026-11-05. This file is a programme
record of an authority directive; it was not authored by the executor.*

---

ECOS-E FUTURE CONCERN DIRECTIVE

DIRECTIVE ID: ECOS-E-FC-001

Title: Provider Configuration, Admissibility, and Configuration Ownership

Status: OPEN

Classification: Future Concern

Consumer: ECOS-E:6

Authority: figurativelycthulhu

Origin: Observations arising from ECOS-E:2 (Object Model Discovery) and
ECOS-E:3 (Engine Assessment)

Context

ECOS-E:1 through ECOS-E:3 established:

Provider Discovery → Provider Representation → Provider Consumption

but did not determine: Provider Configuration.

The programme can now describe:

What a provider is

How it is represented

How it is consumed

but cannot yet describe:

How a provider is configured for a specific deployment.

Examples include:

Endpoint URLs

Authentication Keys

Provider Secrets

Default Models

Deployment-Specific Options

Runtime Configuration Values

The ownership, declaration location, admission behaviour, and validation
model of these configuration concerns remain intentionally unresolved.

Concern Statement

Determine: Where provider configuration belongs within the accepted
platform model.

Specifically determine:

What the provider declares.

What the deployment supplies.

What the engine validates.

What the runtime consumes.

without introducing architecture changes unless validation evidence
demands them.

Discovery Questions

DQ-C1 — Configuration Ownership

Determine whether configuration information belongs to:

Provider Declaration

Plugin Manifest

Scenario

Chord

Runtime

Other Existing Artefact

or a combination thereof.

DQ-C2 — Configuration Schema Declaration

Determine whether a provider may declare:

Configuration Requirements

Configuration Schema

Configuration Constraints

as declaration content.

Examples:

Required Fields

Optional Fields

Secret Fields

Type Constraints

Validation Rules

Determine whether this capability is already supported by accepted
declaration mechanisms or requires future consideration.

DQ-C3 — Scenario / Chord Compatibility

Evaluate existing Scenario Definitions and Chord Definitions and determine:

Can current syntax express provider configuration?

Can provider-specific values be supplied without syntax modification?

Can configuration be expressed without weakening portability?

This question is mandatory.

No assumption shall be made that new syntax is required.

The burden is: What can existing Chord structures already represent? —
before considering any extension.

DQ-C4 — Admissibility

Determine whether admissibility may be strengthened through schema-driven
configuration validation.

Illustrative flow:

Provider → Configuration Requirements → Supplied Configuration → Admission
Validation → Hydration → Runtime Availability

Determine whether admissibility may answer: Is a provider correctly
configured for use? — prior to runtime execution.

DQ-C5 — Secret Ownership

Determine ownership and lifecycle of:

API Keys

Tokens

Credentials

Connection Secrets

Certificates

The work unit shall identify:

Declaration Ownership

Configuration Ownership

Runtime Ownership

without entering trust-policy definition territory.

DQ-C6 — Provider Documentation

Determine whether validated reference providers should produce:

Provider Configuration Guide

Provider Consumption Guide

Provider Validation Guide

as part of reference-provider outputs.

This question exists because ECOS-E now understands providers but has not
yet established how future users configure them.

Working Hypothesis

The following is a hypothesis only. It is not an architecture decision.

Provider Manifest → Configuration Schema → Scenario / Chord → Configuration
Values → Admission Validation → Hydration → Runtime Execution → Observation

ECOS-E:6 is explicitly authorised to validate or falsify this hypothesis.

Explicit Non-Decisions

This directive does not authorise:

New Chord Syntax

New Scenario Syntax

New ADRs

Architecture Changes

Configuration Architecture

Trust Architecture Changes

The purpose is discovery and validation only.

Expected Outcome

ECOS-E:6 should produce a finding answering:

How are provider configuration requirements declared?

How are configuration values supplied?

How is admissibility verified?

Can existing Scenario and Chord structures support these needs?

using evidence obtained during reference-provider implementation and
validation.

Closure Condition

This concern may be considered resolved when ECOS-E can demonstrate at
least one validated provider configured through the accepted platform and
can explain:

What was declared.

What was supplied.

Where it was supplied.

Why admission succeeded.

Why the resulting approach is acceptable.

or can provide evidence that the accepted baseline is insufficient.