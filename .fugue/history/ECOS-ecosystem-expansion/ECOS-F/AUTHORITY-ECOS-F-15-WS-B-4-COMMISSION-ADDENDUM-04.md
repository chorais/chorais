AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01
ADDENDUM-04
Signal Runtime, Concurrency and Handler Model

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-WS-B-4-COMMISSION-01
 Status: ACTIVE ADDENDUM

1. Purpose

Signal carriage alone is insufficient.

The Understanding Layer requires a consistent signal-processing model that supports:

Deterministic Persistence

Asynchronous Processing

Replay

Extension

Observability


without allowing signals to become hidden execution paths.

The Authority therefore establishes runtime expectations for signal dispatch and signal consumption.

2. Signal Runtime Principles

SRP-1

Signals are observed.

Signals are carried.

Signals are replayed.

Signals do not directly govern.

SRP-2

Signal processing is asynchronous.

Understanding execution is not blocked
by signal consumers.


unless explicitly configured.

SRP-3

Signal delivery is bounded.


No signal system may allow:

Unbounded goroutine creation

Unbounded queues

Unbounded retries

Infinite replay loops

SRP-4

Signal handlers are extensions.

Signal handlers are not the runtime.


The runtime remains correct even when:

Zero handlers exist.

3. Concurrency Requirements

CONC-1

Bounded Parallelism

Signal dispatch shall support:

Concurrent delivery


but must be bounded through a configurable concurrency limit.

Examples:

MaxConcurrentHandlers

Worker Pool

Bounded Dispatcher

CONC-2

Backpressure

Signal delivery must define behaviour when:

Consumers are slow.

Consumers are unavailable.

Consumers fail.


Behaviour must be explicit.

No silent dropping is permitted.

CONC-3

Isolation

A handler failure:

Must not corrupt
Understanding execution.


Signal consumers are isolated execution surfaces.

CONC-4

Ordering

Ordering shall be:

Per Event deterministic.


The runtime shall always preserve:

Event Order
Signal Generation Order


within a single Understanding Event.

Cross-event ordering is not guaranteed.

4. Cancellation Model

CXL-1

Signal handlers must receive:

Context


and honour cancellation.

CXL-2

Understanding Runtime cancellation:

does not invalidate
already-persisted events.

CXL-3

Replay cancellation:

must leave
historical records unchanged.

5. Retry Semantics

RET-1

Signal retries are:

Handler-level


not:

Runtime-level.

RET-2

A retry must never create:

Duplicate Understanding Events

Duplicate Engrams

Duplicate Assertions

RET-3

Retry attempts shall be bounded.

Example concepts:

MaxAttempts

RetryTimeout

EscalationThreshold


Implementation remains flexible.

RET-4

Persistent failure becomes:

Escalation

Telemetry

Replay Candidate


not infinite retry.

6. Handler Model

HM-1

Signal handlers shall be interface-driven.

Example only:

type SignalHandler interface {
    HandleSignal(
        ctx context.Context,
        signal SignalEnvelope,
    ) error
}


This example is illustrative only.

HM-2

Handlers should be:

Replaceable

Composable

Discoverable

Testable


without modifying runtime code.

HM-3

Handler registration should remain explicit.

Example only:

dispatcher.Register(signalType, handler)

HM-4

Signals may be dispatched to:

Zero
One
Many


handlers.

7. Dispatcher Example

Illustrative only. Not normative.

type Dispatcher interface {
    Dispatch(
        ctx context.Context,
        signals []SignalEnvelope,
    ) error
}


Possible behaviour:

Receive Event Signals

↓

Apply Routing Rules

↓

Schedule Handlers

↓

Execute Concurrently

↓

Collect Outcomes

↓

Escalate Failures


The pattern is normative.

The implementation is not.

8. Candidate Signal Types

The Authority recognises the following signal families as first-class runtime concerns.

These are categories, not registry classes.

Observation Signals

New Evidence

Changed Evidence

Missing Evidence

Contradiction Detected

Confidence Shift

Understanding Signals

Understanding Started

Understanding Completed

Understanding Failed

Re-Evaluation Requested

Replay Requested

Engram Signals

Engram Candidate Created

Engram Accepted

Engram Rejected

Engram Retired

Knowledge Signals

Derived Assertion Proposed

Assertion Promoted

Assertion Challenged

Assertion Retired

Governance Signals

Review Requested

Approval Requested

Approval Granted

Approval Rejected

Escalation Required

Technical Signals

Handler Failure

Provider Failure

Replay Failure

Persistence Failure

Visibility Failure

9. Signal Envelope Example

Illustrative only.

type SignalEnvelope struct {
    SignalId         string
    SignalType       string
    EventId          string
    Timestamp        time.Time

    RequestedBy      string
    ExecutedBy       string

    PerspectiveId    string
    EngramId         string

    Metadata         map[string]any
}


This structure is not normative.

Its responsibilities are.

10. Event Context Example

Illustrative only.

type EventContext struct {
    EventId             string

    PerspectiveId       string
    PerspectiveVersion  string

    LensChain           []string

    UnderstandingConfidence *float64

    Replay              bool
}


Again:

Responsibilities
=
Normative

Structure
=
Illustrative

11. Acceptance Criteria Additions

RAT-B4-3-11

Signal ordering preserved within an Event.

RAT-B4-3-12

Cancellation honoured.

RAT-B4-3-13

Concurrent handler execution bounded.

RAT-B4-3-14

Handler failure isolation verified.

RAT-B4-3-15

Replay reproduces signal delivery order.

RAT-B4-3-16

Retry logic does not create duplicate runtime artefacts.

12. Authority Intent

Signals are the primary bridge between:

Understanding Events

Engram Production

Re-Evaluation

Governance


The Authority expects:

Asynchronous execution

Bounded concurrency

Replayability

Deterministic ordering

Handler isolation


to be established early, because they will become foundational assumptions throughout the remainder of:

WS-B

WS-C

WS-D

WS-E

WS-F.


The intent is to make signal consumers easy to define and easy to reason about while ensuring that the Understanding Runtime remains deterministic, governable and replayable.
