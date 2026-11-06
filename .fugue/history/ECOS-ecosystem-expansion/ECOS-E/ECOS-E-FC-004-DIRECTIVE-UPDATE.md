# ECOS-E-FC-004 — Directive Update (Filtered Posture)

DIRECTIVE UPDATE

Authority:
figurativelycthulhu

Target:
ECOS-E-FC-004
Provider Configuration Governance

Classification:
Scope Expansion
Clarification

Status:
APPROVED FOR RECORDING

## Context

During authority review of FC-004 scope, an additional governance posture was identified for evaluation within the:

Unknown Configuration Handling


workstream.

The existing candidate postures are:

Ignore

Warn

Reject


These are not considered exhaustive.

A fourth governance posture shall be added:

Filtered


No preferred outcome is authorised by this directive.

The burden remains evidence.

## FC-004 Update
Workstream O-2
Unknown Configuration Handling

Replace:

Evaluate possible postures:

Ignore

Warn

Reject


with:

Evaluate possible postures:

Ignore

Warn

Reject

Filtered


## New Definition
Filtered

Definition:

Configuration may
successfully traverse
admission and hydration.

Prior to provider execution,
configuration is reduced to
the provider's recognised
configuration surface.

Unknown configuration keys
are removed from the runtime
configuration supplied to
the provider.

Provider execution receives
only recognised settings.


Illustrative example:

Input:

{
  "top_k": 5,
  "temperature": 0.7,
  "unknown_flag": true
}

↓

Provider Consumption Surface

↓

{
  "top_k": 5,
  "temperature": 0.7
}

↓

Provider Runtime


The example is illustrative only and does not authorise implementation.

## Additional Discovery Question

Add:

### DQ-O2-4

Determine whether:

Filtered


represents a distinct governance posture from:

Ignore

Warn

Reject


Specifically evaluate:

Operator Transparency

Configuration Safety

Runtime Determinism

Admission Complexity

Provider Simplicity

Debuggability

Future Provider Families

## Explicit Guidance

The assessment shall distinguish between:

Ignored

and

Filtered


because the two postures make different guarantees.

Ignore
Unknown configuration
reaches the provider and
may be silently unused.

Filtered
Unknown configuration
is removed before provider
consumption.


These postures shall not be treated as equivalent unless evidence demonstrates they are functionally indistinguishable.

## Expected Outcome

FC-004 shall evaluate at least four candidate governance postures:

Ignore

Warn

Reject

Filtered


and determine:

Whether provider
configuration should be:

Consumed

Filtered

Warned

Rejected

or some combination
thereof.


No governance decision is authorised by this directive.

The objective remains evidence collection and governance assessment only.
