AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01
ADDENDUM-05
Stimulus Surface Conformance

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01
 Related Source: IA-06-stimulus-surface-contract.md
 Status: ACTIVE ADDENDUM

1. Purpose

The Authority determines that:

Signal Carriage

Signal Handling

Signal Dispatch

Signal Replay


must operate in the spirit, meaning and architectural boundaries established by:

IA-06-stimulus-surface-contract.md.


This addendum prevents the Understanding Runtime from evolving a signal system that contradicts the Stimulus Surface doctrine.

2. Fundamental Constraint

The Authority adopts the following statement as binding:

Stimulus records observation.

Understanding interprets observation.

Governance evaluates consequences.


Understanding Runtime signals shall therefore be treated as:

Stimulus Events


and not as:

Knowledge

Truth

Authority

Governance Decisions

3. Signal Ownership Boundary

The Understanding Runtime may:

Emit Stimulus

Record Stimulus

Carry Stimulus

Replay Stimulus


The Understanding Runtime may not:

Aggregate Stimulus

Convert Stimulus into Confidence

Convert Stimulus into Trust

Convert Stimulus into Maturity

Convert Stimulus into Governance Decisions


Those remain outside IA-06 ownership.

4. Stimulus Conformance Requirements

The signal implementation shall honour:

IA-06.1
IA-06.2
IA-06.3
IA-06.4
IA-06.5


and explicitly demonstrate compliance with:

IA-06-AC1 through IA-06-AC23


where applicable.

5. Signal Dispatch Interpretation

The Authority clarifies that runtime dispatching does not replace Stimulus Surface ownership.

The approved asynchronous model shall therefore be interpreted as:

Stimulus Surface
    emits

Handlers
    observe


and not:

Stimulus Surface
    decides

Handlers
    mutate

6. Handler Responsibilities

Signal handlers remain:

Observers

Consumers

Reactors


and not:

Authorities

Promoters

Governors


Specifically, no signal handler may directly:

Create Assertions

Promote Assertions

Accept Engrams

Modify Confidence

Modify Trust

Modify Maturity


without initiating a separate governed process.

7. Stimulus Event Contract Alignment

Signal envelopes and handler payloads shall remain capable of representing:

Event Id

Event Type

Event Category

Source

Subjects[]

Timestamp

Magnitude

Context

Metadata

Provenance


whether natively or via lossless projection.

The implementation need not mirror IA-06 structures exactly.

The implementation must preserve IA-06 semantics.

8. Signal Categories

The Authority aligns M-B4-3 signal families with IA-06 categories.

Usage Signals

Examples:

AssertionUsed

AssertionRetrieved

RelationshipReferenced

EngramReferenced

Interpretation Signals

Examples:

AssertionSelected

AssertionCentralToInterpretation

RelationshipUsed

RelationshipCentralToInterpretation

InterpretationSupport

CoOccurrenceObserved

Lifecycle Signals

Examples:

EngramMaterialised

EngramRehydrated

EngramArchived

Review Signals

Examples:

Challenged

Corroborated

Reviewed

Runtime Signals

Additional F:15 family.

Examples:

UnderstandingStarted

UnderstandingCompleted

UnderstandingFailed

ReplayRequested

ReplayCompleted


These are permitted as Understanding Runtime observations and shall follow IA-06 ownership rules.

9. Bounded Concurrency Clarification

The bounded-concurrency requirements from ADDENDUM-04 remain valid.

Additional requirement:

Stimulus delivery
must be loss tolerant.


Specifically:

Missed Events

Delayed Events

Duplicate Events


must not compromise:

Knowledge Correctness

Engram Correctness

Understanding Correctness


which aligns directly with IA-06 reliability principles.

10. Replay Conformance

Replay shall preserve:

Observed Stimulus


rather than recomputing it.

Replay may generate:

Replay Stimulus


but must distinguish:

Historical Observation

Replay Observation


as different event sources.

11. Acceptance Criteria Additions

RAT-B4-3-17

Stimulus Event immutability verified.

No emitted signal may be modified in place.

RAT-B4-3-18

Loss-tolerance verified.

Duplicate and delayed signal delivery does not alter:

Knowledge

Confidence

Trust

Maturity

RAT-B4-3-19

Signal handlers operate correctly with:

Zero consumers

One consumer

Many consumers

RAT-B4-3-20

Stimulus Surface remains observation-only.

No signal pathway directly mutates:

Assertions

Engrams

Confidence

Trust

Maturity

RAT-B4-3-21

Multi-subject stimulus events supported.

At least one event demonstrates:

Multiple Assertions

Multiple Relationships

Mixed Artefact References


within a single signal.

12. Authority Determination

The Authority determines:

Signals
within F:15


shall be implemented
as Stimulus Surface artefacts
and not as an independent
runtime event model.


The Understanding Runtime is therefore:

A first-class Stimulus emitter


and not:

A replacement
for the Stimulus Surface.


This becomes a binding implementation constraint for:

WS-B-4

WS-D

WS-E

WS-F.
