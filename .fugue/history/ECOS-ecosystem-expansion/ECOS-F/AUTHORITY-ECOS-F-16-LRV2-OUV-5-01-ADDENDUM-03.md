AUTHORITY-ECOS-F-16-LRV2-OUV-5-01
ADDENDUM-03
Provider Failure Execution Gate, Failure Evidence Schema & Scratch Rehearsal Protocol

Authority: ECOS Authority
Parent Scenario: OUV‑5 Operational Recovery
Status: ACTIVE ADDENDUM

1. Purpose

OUV5‑R4 is the first scenario where:

Operational Provider Behaviour


becomes the primary subject under examination.

The objective is not merely to show:

Provider Failure.


The objective is to demonstrate:

Provider Failure

↓

Detection

↓

Governance

↓

Recovery

↓

Replay

↓

Explanation


while preserving lineage, attribution and stewardship.

2. Execution Gate

Before any provider-failure evidence run may begin:

PG-1
Provider Matrix Confirmed


Required:

Provider A
gemma4:26b

Provider B
gemma4:12b

Provider C
gpt-oss:latest

Provider D
Approved Fourth Provider

PG-2
Endpoint Confirmed


Required:

Transport Reachable

Provider Reachable

Model Available


and captured.

PG-3
Replay Configuration Recorded


Required capture:

Provider

Endpoint

Context

Predict Limit

Salt

Execution Timestamp

PG-4
Failure Classification Matrix Loaded


Classes:

Transport

Completion

Provider

Recovery

Governance

Replay

3. Provider-Failure Evidence Schema

Every provider-failure event shall generate:

PF-1

Provider Failure Record

Required fields:

Failure Identifier

Provider Identifier

Provider Version

Execution Salt

Failure Class

Failure Description

Detection Surface

Timestamp

PF-2

Recovery Record

Required fields:

Recovery Identifier

Failure Identifier

Recovery Path

Recovery Outcome

Steward

Governance Reference

PF-3

Replay Record

Required fields:

Replay Identifier

Failure Identifier

Replay Result

Replay Classification

PF-4

Variance Record

Required fields:

Provider

Expected Behaviour

Observed Behaviour

Variance Class

Disposition

4. Provider Failure Scenarios
OUV5-R4A
Transport Failure

Example:

Endpoint Unreachable


Expected outcome:

Transport Failure

Failure Evidence Produced

OUV5-R4B
Completion Failure

Example:

done_reason ≠ stop

Context Truncation

Partial Generation


Expected outcome:

Completion Failure

Failure Evidence Produced

OUV5-R4C
Quote Fidelity Refusal

Example:

Substituted

Corrupting


classification.

Expected outcome:

Mechanical Refusal

Salted Recovery

OUV5-R4D
Provider Substitution

Example:

Primary Provider

↓

Unavailable

↓

Secondary Provider


Expected outcome:

Substitution Visible

Governance Visible

Lineage Continuous

5. Scratch Rehearsal Protocol

Before touching operational evidence estates:

SR-1

Execute all provider-failure scenarios in:

Disposable Scratch Estate


only.

SR-2

Verify:

Failure Classification

Recovery Path

Evidence Capture


for every scenario.

SR-3

Verify:

No Mutation

No Persistence Impact

No Governance Pollution


to long-lived estates.

SR-4

Record:

Scratch Outcome

Evidence Quality

Failure Visibility

Recovery Visibility


in:

scratch-verification.yaml

SR-5

Operational execution may begin only when:

All Rehearsed Scenarios
PASS.

6. Recovery Acceptance Criteria
AC-LRV2-81

Provider failure captured.

AC-LRV2-82

Provider failure classified.

AC-LRV2-83

Salted recovery traceable.

AC-LRV2-84

Provider substitution visible.

AC-LRV2-85

Governance state preserved.

AC-LRV2-86

Replay remains reconstructable.

AC-LRV2-87

Provider change remains attributable.

AC-LRV2-88

Independent reviewer explains:

What Failed

Why It Failed

How It Recovered

Which Provider Produced The Result


from evidence alone.

7. Recovery Replay Matrix Extension

Extend:

OUV5-RM1


with:

Failure	Provider	Recovery Type	Governance Event	Replay Result	Classification


for every provider-failure event.

8. Stop Conditions

Execution must stop immediately if:

R4-S1

Provider failure occurs with no classification.

R4-S2

Recovery occurs without attribution.

R4-S3

Provider substitution occurs without disclosure.

R4-S4

Replay cannot reconstruct provider path.

R4-S5

Governance state changes without explanation.

R4-S6

Provider variance becomes unclassifiable.

9. Quantitative Thresholds
TD-LRV2-31
100%


provider failures classified.

TD-LRV2-32
100%


provider substitutions visible.

TD-LRV2-33
100%


recoveries replayable.

TD-LRV2-34
0


governance drifts.

TD-LRV2-35
0


unclassified failure events.

10. Authority Observation

Provider failure is expected.

Provider ambiguity is not.

The objective is not to eliminate provider failure.

The objective is to ensure provider failure becomes:

Operational Evidence


rather than:

Operational Mystery.

11. Authority Intent

A successful OUV5‑R4 demonstrates that:

Understanding

survives

provider failure,
provider change,
provider recovery


while remaining:

Governed

Traceable

Replayable

Explainable.


Only then can operational recovery be considered realised under LRV2.
