# ECOS-F:3 — Register Completion & Knowledge Model Derivation

## Purpose

ECOS-F has a certified persistence architecture (three certified
providers, certified cross-provider equivalence, certified restart
behaviour) but its knowledge-layer record model exists only as
class-level skeletons: the canonical register's 42 staged classes
(CCR-STAGE-1..42) have no field-level derivations. This tranche
discharges that inherited obligation (IC-1) by converting every staged
class into a complete field-level specification — identity, fields,
relationships, constraints, lifecycle expectations — so future
capability work proceeds from completed specifications rather than
staged concepts.

## Success Criteria

- SC-1: IC-1 is discharged.
- SC-2: Every staged register class possesses a field-level derivation.
- SC-3: No knowledge-layer class remains a placeholder.
- SC-4: Dependency chains for future capability work are explicit.
- SC-5: Future collection and relationship work can proceed from
  completed specifications rather than staged concepts.

## In Scope

Field-level register derivation for CCR-STAGE-1..42 across the staged
knowledge-layer families (FA, FB, FC, FD, FE, FF); contract derivation
(identity, fields, relationships, constraints, lifecycle expectations)
for staged classes; explicit dependency mapping between Collections,
Relationships, Discovery, Understanding and the underlying register.
Classification: Contract-Capable · Model-Defining · Non-Implementation.

## Out of Scope

Implementing Update, Delete, Query, Indexing, Pagination, Transactions
or Concurrency; implementing Collection Persistence, Relationship
Persistence, Discovery, Understanding, Governance Runtime, Mesh or
Federation; delivering Collections, Relationships, Discovery,
Understanding or Corpus Construction. Knowledge Corpus construction
remains outside ECOS-F scope and requires separate programme authority.

## Expected Deliverables

- Field-level derivations for all 42 staged register classes
- Discharge of IC-1 (CC-2 residual register derivations closed)
- Dependency map for future capability work
- ECOS-F:3:1 Register Audit & Derivation Baseline as the authoritative
  inventory and derivation sequence
- IC-5-compliant results artefacts for every executed work unit

## Potential Follow-On Work

Successor capability expansion per the ECOS-F Post-Closure Strategic
Assessment: persistence capability extension (OP-1..OP-7 subset), record
envelope & lifecycle (IC-4 / OP-13 / OP-14), collection & relationship
persistence (OP-15/OP-16), discovery & understanding surfaces, platform
& federation. All succession is authority-directed; nothing is opened by
this tranche.

## Executive Summary

ECOS-F:3 completes the knowledge model that ECOS-F:1 staged and
ECOS-F:2's closure identified as the principal remaining blocker: the
42 class-level register entries become fully derived field-level
specifications, discharging inherited obligation IC-1. The tranche is
model-defining and non-implementation — it produces the completed
register, dependency map and contract derivations that let future
tranches build collection persistence, relationship persistence,
discovery and understanding on solid specifications. It does not build
any of those capabilities, and it does not construct the Knowledge
Corpus.

> Informational and non-authoritative (FM-M1). The authoritative records
> of this tranche remain the session log, DECOR, ADRs, and authority
> records.
