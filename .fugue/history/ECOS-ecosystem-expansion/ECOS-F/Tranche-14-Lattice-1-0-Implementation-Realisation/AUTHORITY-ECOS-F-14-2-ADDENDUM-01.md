# AUTHORITY-ECOS-F-14-2-ADDENDUM-01
## Object Addressability and Registry Coverage

| | |
|---|---|
| Authority | ECOS Authority |
| Act ID | AUTHORITY-ECOS-F-14-2-ADDENDUM-01 |
| Parent Commission | AUTHORITY-ECOS-F-14-2-COMMISSION-01 |
| Tranche | ECOS-F:14 |
| Workstream | WS-14-B Topology & Addressing Realisation |
| Status | ACTIVE ADDENDUM |

## Purpose

This addendum clarifies the intended scope of addressability within WS-14-B.

The Authority determines that addressability is not restricted to infrastructure objects.

The addressing model shall extend to the durable object families that comprise the Lattice knowledge and execution estate.

The objective is:

> Every durable lattice object must be identifiable, addressable, locatable, discoverable, queryable, and resolvable through the authorised registry and addressability systems, unless explicitly exempted by doctrine.

## Object Coverage Requirement

WS-14-B shall produce an object-addressability model covering at minimum the following object families.

### Authority Family

Authority · Authority Domain · Authority Record · Authority Association

Registry: **AUTHORITY**

### Identity Family

Identity · Principal · Node Identity · Address Identity

Registry: **IDENTITY**

### Topology Family

Lattice · Lattice Family · Sub-Lattice · Boundary · Topology · Topology Segment · Containment Structure

Registry: **TOPOLOGY**

### Routing Family

Route · Route Segment · Route Definition · Discovery Path · Resolution Path

Registry: **ROUTING**

### Capability Family

Capability · Capability Group · Capability Declaration · Capability Contract

Registry: **CAPABILITY**

### Knowledge Family

Assertion · Perspective · Lens · Engram · Memory · Recorded Artefact · Evidence Record · Observation · Finding · Disposition · Decision

Proposed registry classification: **CAPABILITY** or new **KNOWLEDGE** family subject to Registry review.

WS-14-B shall define and justify the chosen placement.

### Governance Family

ADR · Commission · Review · Resolution · Directive · Mandate · Charter · Workstream · Gate

Registry placement to be defined.

## New Backlog Item

Create:

**BL-A-9 — Object Addressability Model**

### BL-A-9 Deliverable

Produce the **Object Addressability Specification** covering:

- Identity Model
- Address Model
- Resolution Model
- Registry Mapping
- Verification Model

for all covered object families.

## Required Registry Mapping

WS-14-B shall include, for every supported object class:

| Object Type | Registry Family | Address Pattern | Resolution Mechanism | Verification Mechanism |

Example:

| Object | Registry | Address | Resolve | Verify |
|---|---|---|---|---|
| Assertion | CAPABILITY | `assertion:` | registry lookup | identity validation |
| Perspective | CAPABILITY | `perspective:` | registry lookup | identity validation |
| Lens | CAPABILITY | `lens:` | registry lookup | identity validation |
| Engram | CAPABILITY | `engram:` | registry lookup | identity validation |

Final formats may differ but equivalent mappings are required.

## Additional Acceptance Criteria

Add:

- **AC-21** — Every durable object family has a declared registry mapping.
- **AC-22** — Every mapped object family possesses a canonical address format.
- **AC-23** — Every mapped object family can be resolved through the addressing system.
- **AC-24** — Every mapped object family can be located through registry queries.
- **AC-25** — Object addressability is demonstrated through executable verification.
- **AC-26** — The Authority can select any object family and demonstrate lookup, resolution, inspection, verification through operator-visible interfaces.

## Follow-On Commission

Because this work is likely substantial, a dedicated sub-work package is simultaneously created: **AUTHORITY-ECOS-F-14-2B-COMMISSION-01** — Object Model Addressability and Registry Integration.

## Authority Intent

WS-14-A built the registry.

WS-14-B shall make the object model inhabitable.

The purpose of addressability is not merely to locate infrastructure. The purpose of addressability is to make the entire lattice estate discoverable, navigable, resolvable and operable.

This ensures that Lattice 1.0 delivers an addressable knowledge graph substrate rather than only an addressable infrastructure substrate.
