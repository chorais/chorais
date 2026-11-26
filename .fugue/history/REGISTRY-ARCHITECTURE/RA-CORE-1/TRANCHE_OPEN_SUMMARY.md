# RA-CORE:1 — Registry Core

## Purpose

REGISTRY-ARCHITECTURE's first tranche exists to recover, extract,
formalise, and specify the irreducible registry model currently embodied
within Chorais (the RegistryHub implementation) and related architecture
records — independent of language, runtime, platform, or implementation.
RA-CORE:1 establishes the architectural foundation for the remainder of
the programme: before taxonomy, relationships, APIs, or federation can be
specified, the programme needs an authoritative answer to "What is the
Registry?" that does not depend on any implementation.

## Success Criteria

- The four deliverables are produced and ratified: `registry-core-v1.md`,
  `registry-object-v1.md`, `registry-identity-v1.md`, and
  `registry-architecture-corpus-review-v1.md`.
- All architecture corpus sources (SAC-1..SAC-5) are reviewed, and each
  recovered source is classified Accepted / Modified / Rejected / Deferred
  with rationale.
- The registry, Registry Object, and identity definitions are established;
  architectural concepts are clearly separated from implementation details.
- The corpus review is accepted as the single authoritative input set, so
  the RA-TAX:2 tranche can be chartered without another historical
  deep-dive.
- The Authority can answer "What is the Registry?" without reference to
  Python, Go, Lattice, or RegistryHub implementation details
  (RA-1-COMMISSION-01 §11–§12).

## In Scope

- Analysis of the current RegistryHub estate (RegistryHub · Registry<Type> ·
  RegistryObject), identity, authority, evidence, and lineage models, and
  registry boundaries — determining what is Architectural, what is
  Implementation, and what is Accidental.
- Execution of the supporting architecture corpus review SAC-1..SAC-5
  (historical Fugue records; the ADR corpus; ECOS-F platform decisions;
  Lattice foundation analysis; the registry design corpus).
- Answering the commission's mission and architecture questions Q-1..Q-8.
- Authoring the four implementation-neutral specification deliverables.

## Out of Scope

- Developing Go code; modifying RegistryHub; implementing Lattice or
  Multi-Lattice.
- Defining federation or replication (RA-FED:5).
- Designing APIs (RA-API:4).
- Opening runtime work or performing runtime migration.
- Replacing RegistryHub.

Implementation authority remains reserved to successor programmes.

## Expected Deliverables

- `registry-core-v1.md` — authoritative definition of the registry.
- `registry-object-v1.md` — authoritative definition of the registry object.
- `registry-identity-v1.md` — authoritative identity model.
- `registry-architecture-corpus-review-v1.md` — recovered architecture
  corpus and disposition review; the single authoritative input set for
  the remainder of the programme.

## Potential Follow-On Work

- RA-TAX:2 (Registry Taxonomy) — the expected successor tranche, chartered
  from this tranche's outputs (RA-1-COMMISSION-01 §13).
- Approval-gated promotion of the ratified deliverables into
  `docs/architecture/`/`docs/design/` (a later governance step; B7).
- The SAC-2 ADR catalogue (Still Valid / Superseded / Open / Requires
  Reassessment) may feed later ADR lifecycle work.

## Executive Summary

RA-CORE:1 is the foundation tranche of REGISTRY-ARCHITECTURE, the
programme that specifies The Registry — not A Registry. Rather than
documenting how the existing RegistryHub code is built, the tranche
extracts the architecture behind it: what a registry fundamentally is,
what a registry object is, and how identity, authority, evidence, and
lineage behave at the architectural level. It does this by reviewing the
programme's supporting corpus of prior analysis (historical Fugue
records, ADRs, ECOS-F platform decisions, Lattice foundation work, and
prior registry design discussions) and reconciling that material into a
single authoritative input set. Its outputs — the core registry
definition, the object definition, the identity model, and the corpus
review — become the ground the remaining four tranches (taxonomy,
relationships, APIs, federation) build on. The tranche writes no
implementation code and modifies nothing in RegistryHub.

> Informational and non-authoritative (FM-M1). The authoritative records
> of this tranche remain the session log, DECOR, ADRs, and authority
> records.
