# AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-01 — Descriptor Runtime Realisation

> Filed verbatim from the Authority's plain-text-block act (received 2026-12-07), normalised into the house act format — content words preserved verbatim; standing formatting-normalisation disclosure applies. This commission accepts the executor's finding that the Descriptor Architecture is defined but not yet realised (the harness executes from CLI inputs) and commissions the corpus infrastructure bridge: descriptor loading, validation, digest generation, runtime binding and journal binding — nothing else; no corpus examples (EX-K1, SUN, EX-P5) may be created. It fixes deliverables A1-D1..A1-D6, the required runtime behaviour (Load → Validate → Digest → Bind before any runtime stages), mandatory journal surfaces (Descriptor Digest · Schema Version · Descriptor Identity · Descriptor Metadata), digest requirements (content-only, timestamp-ignoring, reproducible), acceptance criteria AC-A1-R-1..10, golden tests RAT-A1-R-G1..G5 and failure tests RAT-A1-R-F1..F5. Successful completion immediately unlocks S4 EX-K1 execution.

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-01
Programme: ECOS-F:15 Lattice Realisation Validation
Status: COMMISSIONED
Classification: Corpus Infrastructure Bridge

## 1. Purpose

The Authority accepts the finding that:

Descriptor Architecture


is defined but not yet realised.

The current harness executes from:

CLI Inputs


while the intended model is:

Descriptor
→ Harness
→ Runtime
→ Journal


This commission closes that gap.

## 2. Scope

Implement only:

Descriptor Loading

Descriptor Validation

Descriptor Digest Generation

Descriptor Runtime Binding

Descriptor Journal Binding


Nothing else.

## 3. Explicit Non-Goals

This commission shall not:

Create EX-K1

Create SUN

Create EX-P5

Create Any Corpus Example


Those remain future examples.

The objective is infrastructure only.

## 4. Deliverables

A1-D1

Descriptor Loader

A1-D2

Descriptor Validation Runtime

A1-D3

Descriptor Digest Runtime

A1-D4

Descriptor → Runtime Binding

A1-D5

Descriptor → Journal Binding

A1-D6

Descriptor Realisation Verification Report

## 5. Required Runtime Behaviour

The harness shall execute:

Descriptor File


rather than:

Hard-Coded Runtime Inputs.


Every example execution must begin with:

Load Descriptor

Validate Descriptor

Generate Descriptor Digest

Bind Runtime Inputs

Bind Journal Metadata


before any runtime stages execute.

## 6. Journal Requirements

The following become mandatory journal surfaces:

Descriptor Digest

Schema Version

Descriptor Identity

Descriptor Metadata


answering:

What was executed?


without reviewing source code.

## 7. Descriptor Digest Requirements

The descriptor digest shall:

Depend only on descriptor content

Ignore execution timestamp

Remain reproducible

Remain replayable


and support:

RAT-A1-G2

RAT-A1-G3.

## 8. Acceptance Criteria

AC-A1-R-1

Descriptor loading operational.

AC-A1-R-2

Descriptor validation operational.

AC-A1-R-3

Descriptor digest operational.

AC-A1-R-4

Descriptor → runtime mapping operational.

AC-A1-R-5

Descriptor → journal mapping operational.

AC-A1-R-6

Descriptor metadata visible in journal.

AC-A1-R-7

No example-specific runtime branches remain.

AC-A1-R-8

All descriptor validation failures occur before runtime execution.

AC-A1-R-9

Journal digest remains deterministic.

AC-A1-R-10

The harness is ready for EX-K1 execution.

## 9. Golden Tests

RAT-A1-R-G1

Descriptor loads successfully.

RAT-A1-R-G2

Descriptor digest stable.

RAT-A1-R-G3

Descriptor metadata present in journal.

RAT-A1-R-G4

Descriptor drives runtime inputs.

RAT-A1-R-G5

Descriptor drives replay artefacts.

## 10. Failure Tests

RAT-A1-R-F1

Missing required field.

Pass:

Refused before runtime execution.

RAT-A1-R-F2

Unknown schema version.

Pass:

Refused.

RAT-A1-R-F3

Unknown capability declaration.

Pass:

Refused.

RAT-A1-R-F4

Descriptor/runtime mismatch.

Pass:

Refused.

RAT-A1-R-F5

Missing descriptor digest.

Pass:

Refused.

## 11. Acceptance Gate

The bridge may only be marked:

COMPLETE · ACCEPTED


when:

All AC-A1-R-* PASS

All Golden Tests PASS

All Failure Tests PASS


and:

EX-K1
can execute
without any hard-coded
example-specific input.

## 12. Authority Intent

The purpose of this commission is simple:

Move from:

Example Logic
inside the Harness


to:

Example Logic
inside Descriptors.


Only then can:

EX-K1


be accepted as the first trusted evidence example of the Lattice Realisation Validation programme.

Successful completion of this bridge immediately unlocks:

S4
EX-K1


execution.
