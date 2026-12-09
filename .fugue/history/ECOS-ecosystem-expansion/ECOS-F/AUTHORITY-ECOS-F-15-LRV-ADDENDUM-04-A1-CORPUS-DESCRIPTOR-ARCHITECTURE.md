# AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 — LRV-H1-A1 Corpus Descriptor Architecture

> ⚠ **ACT-ID COLLISION DISCLOSED AT FILING.** The Authority delivered this act under the Act ID `AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04` — a stem already held by the earlier-filed S2 Realisation Matrices addendum (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04.md`, filed this session as the parent of AUTHORITY-ECOS-F-15-LRV-S2-DISPOSITION-01). Two distinct acts therefore share one Act ID stem. Per the no-silent-reconciliation discipline, the pre-existing S2 addendum file is **not** altered, renumbered or overwritten; this act is filed **verbatim** under the disambiguating filename shown above, with its verbatim Act ID preserved inside the act body. The executor recommends the Authority issue a corrected or superseding Act ID (e.g. `AUTHORITY-ECOS-F-15-LRV-ADDENDUM-05` or `AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04-A1`) so the filing estate carries a unique stem of record. Filed verbatim from the Authority's plain-text-block act (received 2026-12-07), normalised into the house act format — content words preserved verbatim; standing formatting-normalisation disclosure applies. This addendum determines that example logic must not be hard-coded into the harness: every LRV example shall execute through a declarative descriptor (data, not code) along the canonical path Descriptor ↓ Harness ↓ Runtime ↓ Journal; it fixes the Descriptor Schema v1 baseline, validation rules DV-1..DV-5, evolution rules SE-1..SE-4, acceptance criteria AC-A1-1..6 and the RAT-A1 golden/failure validation battery; and directs production of LRV-H1-A1-D1..D5 before further corpus examples are authored.

Authority: ECOS Authority
Parent Workstream: Lattice Realisation Validation
Parent Artefact: LRV-H1 Evidence Journal Architecture
Status: ACTIVE ADDENDUM

## 1. Purpose

The Authority determines that:

Example Logic

must not be

hard-coded into the harness.


The purpose of this addendum is to ensure that:

Examples


are represented as:

Data


and not:

Code.


The LRV programme must demonstrate that Lattice can execute:

Knowledge Models


rather than merely executing:

Example-Specific Functions.

## 2. Governing Principle

The Authority adopts:

Descriptor
    ↓
Harness
    ↓
Runtime
    ↓
Journal


as the canonical execution path.

The following pattern is prohibited:

Example Function
    ↓
Runtime


where the function is specific to a single example.

## 3. Corpus Descriptor Requirement

Every example in:

EX-K*

EX-B*

EX-C*

EX-F*

EX-D*

EX-L*

EX-P*

SUN-P*


shall execute through a descriptor.

No example may require:

Custom Runtime Logic

Example-Specific Branches

Example-Specific Handlers


for execution.

## 4. Descriptor Schema v1

The following schema is the minimum approved baseline.

Example:

```yaml
id: EX-P5

title: What Causes Disease?

domain: philosophy

category: belief-evolution

purpose: >
  Demonstrate competing
  disease theories.

questions:
  - What causes disease?

perspectives:
  - humoral
  - miasma
  - germ-theory
  - systems-biology
  - uncertainty

lenses:
  - evidential
  - contradiction

evidence:
  - id: E1
    source: ...
    content: ...

expected:
  contradictions_visible: true
  governance_bypass_count: 0
  lineage_required: true
```

## 5. Schema Validation Rules

DV-1

Every descriptor must contain:

ID

Title

Domain

Purpose

DV-2

Every descriptor must contain:

Questions


with at least one question.

DV-3

Every descriptor must declare:

Evidence


or explicitly record:

No Evidence


as a test posture.

DV-4

Every descriptor must declare:

Expected Outcomes.

DV-5

Every descriptor must be:

Hashable

Replayable

Auditable


without runtime execution.

## 6. Descriptor Evolution Rules

The Authority explicitly permits:

Schema Evolution


during the LRV programme.

However:

Backward Compatibility

must be maintained.

SE-1

New fields may be added.

SE-2

Existing fields may not silently change meaning.

SE-3

Every schema revision must record:

Version

Reason

Migration Path

SE-4

The harness must remain capable of executing older descriptors.

## 7. Descriptor Classification

Each descriptor shall identify:

Primary Domain

Secondary Domain

Risk Class

Validation Class


Examples:

Knowledge

Belief

Philosophy

Contradiction

Discovery

Decision-Making

Governance

## 8. Corpus Coverage Metadata

Descriptors shall support:

Knowledge

Relationships

Assertions

Candidates

Engrams

Review

Re-Evaluation

Maturity

Replay

Discovery


coverage declarations.

The eventual:

RV-D7
Coverage Matrix


should be generated from descriptor metadata whenever possible.

## 9. Descriptor → Journal Mapping

The harness shall demonstrate:

Descriptor
    ↓
Runtime Inputs
    ↓
Runtime Outputs
    ↓
J-1..J-15 Journal


for every example.

This mapping shall be explicit and reviewable.

## 10. Acceptance Criteria

AC-A1-1

Every example executes from a descriptor.

AC-A1-2

No example requires hard-coded execution paths.

AC-A1-3

Descriptors validate before runtime execution.

AC-A1-4

Descriptors can evolve without breaking prior examples.

AC-A1-5

Descriptor metadata generates coverage evidence.

AC-A1-6

Descriptor → Journal mapping is deterministic.

## 11. Golden Validation

RAT-A1-G1

Descriptor executes successfully.

RAT-A1-G2

Same descriptor produces identical journal digest.

RAT-A1-G3

Descriptor metadata appears in journal.

RAT-A1-G4

Coverage matrix generation succeeds.

RAT-A1-G5

Older descriptor revision still executes.

## 12. Failure Validation

RAT-A1-F1

Missing required field.

Pass:

Refused.

RAT-A1-F2

Unknown schema version.

Pass:

Refused.

RAT-A1-F3

Descriptor/runtime mismatch.

Pass:

Refused.

RAT-A1-F4

Descriptor claims unsupported capability.

Pass:

Refused.

## 13. Authority Request To Zed

Before authoring further corpus examples, the Authority directs production of:

LRV-H1-A1-D1
Descriptor Schema Specification

LRV-H1-A1-D2
Descriptor Validation Rules

LRV-H1-A1-D3
Descriptor Evolution Policy

LRV-H1-A1-D4
Descriptor → Journal Mapping

LRV-H1-A1-D5
Descriptor Coverage Model


The schema may evolve as corpus construction proceeds.

However:

Evolution

must be

Versioned

Documented

Replayable


and no descriptor evolution may invalidate prior evidence journals.

## 14. Authority Intent

The purpose of LRV is to demonstrate:

Lattice executes
knowledge models.


Therefore:

Examples


must become:

Declarative Data


rather than:

Procedural Code.


The Authority expects descriptor-driven execution to become the permanent foundation of the Example Corpus, enabling future examples to be authored, reviewed, replayed and validated without modifying the harness itself.
