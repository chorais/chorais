# AUTHORITY-ECOS-F-14-3-ADDENDUM-01
## Provider Independence and Object Lifecycle Realisation

| | |
|---|---|
| Authority | ECOS Authority |
| Act ID | AUTHORITY-ECOS-F-14-3-ADDENDUM-01 |
| Parent Commission | AUTHORITY-ECOS-F-14-3-COMMISSION-01 |
| Tranche | ECOS-F:14 |
| Workstream | WS-14-C CLI & Human Testing Realisation |
| Status | ACTIVE ADDENDUM |

## 1. Purpose

This addendum clarifies and expands the WS-14-C completion criteria.

The Authority determines that successful CLI realisation is not limited to inspection, discovery and verification.

The CLI estate must demonstrate complete lifecycle operation of lattice objects across all supported storage providers.

The objective is:

> A human operator shall be able to: configure, create, discover, query, update, verify, import, export, retire, and inspect lattice objects without direct source-code interaction.

## 2. Provider Independence Requirement

The operator must be able to configure and operate Lattice against:

- Filesystem
- SQLite
- Postgres

using supported configuration surfaces.

Provider choice must not require implementation modification.

### Provider Demonstration Requirement

WS-14-C shall include demonstrations showing:

- Provider Selection
- Provider Initialisation
- Provider Verification
- Provider Usage
- Provider Switching

using executable workflows.

## 3. Object Lifecycle Requirement

The following object families must support operator-accessible lifecycle operations.

### Assertions

Minimum operations: create · show · query · update · retire · export · import · verify

### Perspectives

Minimum operations: create · show · query · update · retire · export · import · verify

### Lenses

Minimum operations: create · show · query · update · retire · verify

### Engrams

Minimum operations: create · show · query · update · retire · verify

### Capability Objects

Minimum operations: show · query · verify — where creation is governed by doctrine.

### Topology Objects

Minimum operations: show · query · verify — through the addressability layer.

## 4. CLI Surface Expansion

The Authority expects implementation of command families conceptually equivalent to:

```
lattice assertion create
lattice assertion update
lattice assertion show
lattice assertion query
lattice assertion retire
lattice assertion export
lattice assertion import
lattice assertion verify

lattice perspective create
lattice perspective update
lattice perspective show
lattice perspective query

lattice lens create
lattice lens query
lattice lens verify

lattice engram create
lattice engram query
lattice engram verify
```

Equivalent command structures may be used if they provide identical capability.

## 5. New Acceptance Criteria

- **AC-CLI-7** — All supported providers are configurable through operator-visible interfaces.
- **AC-CLI-8** — Filesystem, SQLite and Postgres are demonstrated through executable workflows.
- **AC-CLI-9** — Assertions support complete lifecycle management.
- **AC-CLI-10** — Perspectives support lifecycle management.
- **AC-CLI-11** — Object lifecycle operations require no direct repository manipulation.
- **AC-CLI-12** — Equivalent operations produce equivalent outcomes across all supported providers.
- **AC-CLI-13** — Import and export operations are demonstrated.
- **AC-CLI-14** — Created objects are discoverable through registry, addressing and query surfaces.
- **AC-CLI-15** — A new operator can complete the documented workflows without implementation knowledge.

## 6. Authority Intent

Registry exists.

Addressability exists.

Topology exists.

**WS-14-C must prove that a human can actually use them.**
