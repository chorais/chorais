# A — Current Chorais documentation inventory

Date: 2026-11-30. Status: Draft discovery finding, not publication approval.

## Scope and reproducibility

The source corpus is exactly [`docs/`](../../docs/), [`.fugue/`](../../.fugue/),
[`examples/`](../../examples/) and [`reference/`](../../reference/), as clarified
by the commission. Chorais is analysed as an independent, broad platform.
ECOS-F is included, not used as the boundary of the estate.

The [machine inventory](documentation-inventory.json) records every regular file
in these roots, including ignored/untracked source files if present, with path,
byte count, SHA-256, Git tracking state, lexical heading/status hints, review
state and publication eligibility. Symlinks are not followed; cache exclusions
and empty directories are explicit. Filename classes are discovery hints,
not adjudicated governance record classes.

Snapshot: Chorais HEAD `32a834a37bcdf5ff07ae424492c9ca101fc690b2`.
Hashes identify actual working-tree bytes; HEAD alone is not a source snapshot.

| Source root | Files | Discovery significance |
|---|---:|---|
| `.fugue` | 3,046 | Programme history, architecture recovery, authority/review/reconciliation records, current/retired working state, future and candidate work |
| `docs` | 1,197 | Guides, language/runtime/provider references, ADRs, designs, audits, implementation/delivery records and diagrams |
| `examples` | 44 | Chord examples, integration runners, inheritance examples and demonstration assets |
| `reference` | 1 | Engineering-reference scope statement; six named subdirectories are empty in this snapshot |
| **Total** | **4,288** | Census, not count of useful pages or unique concepts |

The census excludes one cache file. Its exact path is retained in the machine
inventory. It finds **3,235 files outside the ECOS-F history subtree**, and
**1,053 within it**. This path-based partition does not classify the subject of
every ADR or other document: ECOS-F-relevant material also exists elsewhere.

## What exists

| Collection | Path-based count | Evidence and limitations |
|---|---:|---|
| Historical programme-record paths | 2,727 | Multiple eras, not merely conversation transcripts; preserve authority and record-class distinctions |
| Architecture-record paths | 157 | Files in the ADR folder, not 157 distinct ratified decisions; E17 records numbering collisions and candidate/corpus mappings |
| Design/architecture paths | 336 | Component models, assessments, experiments, implementation plans and diagrams; status varies |
| Review/audit paths | 132 | Includes existing architecture, adoption and audience-readiness reviews; reuse their evidence and limits |
| Specification paths | 116 | Language, registry, runtime, governance and related contracts; not independently implementation-verified here |
| Future/candidate paths | 237 | Prospective sources, never current-capability evidence merely by their presence |
| Working-state paths | 70 | Programme-specific interpretation required; not interchangeable with historical programme records |
| Example paths | 44 | Current, historical, instructional and future material can coexist |
| Engineering-reference paths | 1 | Scope/governance statement only in this snapshot |
| Other documentation/supporting paths | 468 | Includes onboarding, runtime/provider/CLI/user documentation and Fugue root records |

Counts are mutually exclusive path buckets, not semantic classifications.
The inventory also includes collection/series counts and byte-identical groups.
Byte equality establishes neither precedence nor permission to delete a copy.

### Existing navigation and first contact

[Start Here](../../docs/start-here.md), [developer guide](../../docs/for-developers.md)
and [documentation index](../../docs/index.md) provide real entry routes,
primarily for developers, contributors and agents (E01, E16, E35).
The older [documentation guide](../../docs/DOCUMENTATION_GUIDE.md) contains
snapshot counts and path conventions that must not become current facts (E36).

### Breadth of the platform

The [repository map](../../.fugue/repository-map.md) and
[codebase guide](../../.fugue/codebase-guide.md) describe six peer components:
core runtime, Chord, Cognition, Sutarti, Ensemble and Presence (E24, E34).
Registry, memory, providers, governance, federation and ecosystem/tooling concerns
cross these components. Documentation must not reduce the platform to the
knowledge-fabric model or even to its core execution engine.

### Architecture and vocabulary

There are established definitions and rulings, not a blank conceptual slate.
The [glossary](../../docs/glossary.md) records bounded CEIT/CIET terminology.
[ADR-0099](../../docs/adr/ADR-0099-common-resolution-vocabulary.md) records
resolution vocabulary; memory, engine-boundary, registry and federation records
provide other scoped definitions (E02, E08–E11, E27, E38).
Recovering these is different from designing a new lexicon.

### Existing audience analysis

The [Documentation Reality Catalogue](../../docs/audit/documentation-reality-and-audience-readiness-review-2026/DOCUMENTATION-REALITY-CATALOGUE.md)
already assesses thirteen role-level narratives. It finds stronger runtime/QA
explanations and weaker business, complete extension-author and production
operating narratives (E20). Its ratings concern explainability from reviewed
evidence, not runtime quality, adoption or current production readiness.
The eight commissioned groups remain distinct; old roles inform, not replace,
them.

### History, reconciliation and experiments

The [archaeology review](../../docs/audit/adoption-and-discoverability-review-2026/REPOSITORY-ARCHAEOLOGY.md)
provides an evidence-backed selected chronology, including early language/runtime
work, engine-boundary generalisation and resolution/plugin architecture (E22).
The [history migration report](../../.fugue/HISTORY_MIGRATION_REPORT.md) records
canonical-root and compatibility mappings (E25).
Registry Core and its later acceptance compilation illustrate why a Submitted
source header cannot alone determine current authority (E27–E28).

An unimplemented, dormant, deferred or superseded direction is **not**
automatically an abandoned direction. A complete abandonment/lesson register
has not yet been recovered.

### Examples and reference material

[Basic scena](../../docs/examples/basic_scena.md) and
[replay inspection](../../docs/examples/replay_inspection.md) have documented
test references, not fresh test results (E13–E14).
[Inheritance examples](../../examples/inheritance/README.md) explicitly mix
current examples and future syntax (E31).
The [demo kit](../../examples/demo/README.md) has dependencies outside the
four-folder corpus, plus environment-specific operational details (E30).
It is not a portable production guide.

[Reference scope](../../reference/README.md) expressly describes living
engineering material outside the Fugue documentation envelope (E32).
Its empty subdirectories are a finding about this snapshot, not evidence that
the corresponding knowledge is absent throughout Chorais.

## Coverage honesty

The [evidence package](source-evidence.json) contains selected passages with
exact line spans and whole-source hashes. The census labels other files
`NotReviewed`: titles, dates and hashes do not count as semantic review.

This delivery is a complete **bounded file census** and an initial substantive
semantic discovery package. It is **not** an exhaustive interpretation of
4,288 sources. Remaining file-level semantic work is explicitly tracked by
G15 in the [gap register](documentation-gap-register.json). No full-corpus
commission-success determination is made.

No source in this inventory has been granted public-release eligibility.

## Refresh the census

From the Chorais repository root, using Node.js 18 or later:

```sh
node design-concerns/generated/discovery-census.mjs
```

This replaces only the two census outputs, not the analyses or source records.
Comparison excerpts currently require the sibling Lattice and website
repositories. They are separate X-prefixed evidence, not primary corpus or
inherited policy. Refreshing inventory does **not** refresh semantic conclusions;
review changed hashes and update affected discovery records explicitly.
