# ECOS-F Tranche A — Technology Selection Analysis Report

Status: COMPLETED (repopulated 2026-11-18)
Programme: ECOS-F — Tranche A (Lattice Implementation)
System ownership: Lattice. Lattice is an independent system with its own
technology considerations and choices, separate from Chorais and Chord.
No Chorais or Chord technology decision transfers to Lattice by this
report; the decisions recorded here bind Lattice only. Governance and
execution remain linked to the ECOS work stream as Lattice is an output
of ECOS-F.

Provenance note: this file was found zero-byte when drawn for Tranche A
Opening Preparation (2026-11-18, `wc -c` = 0). Consistent with the
Authority's standing direction that ECOS-F artefacts no longer be
zero-byte, and per the Tranche A Opening Preparation direction
(Objective 1 — review and validate), the report has been repopulated
here from the recorded inputs: the ACA-12 Work Package constraints
(WP-01…WP-08), the Lattice repository bootstrap evidence, and the
authoritative architecture corpus. Validation outcome: the prior
"complete" state was not evidenced on disk; this document now constitutes
the analysis of record.

---

# 1. Inputs and Constraints

## Recorded constraints (ACA-12 direction)

```text
WP-01  Repository Structure
WP-02  Contract Strategy
WP-03  Go Module Bootstrap
WP-04  ADR-0140 Contract Generation
WP-05  Filesystem Persistence Provider
WP-06  Assertion Persistence Path
WP-07  Contract Validation
WP-08  Integration Test Execution
```

WP-03 names Go explicitly; WP-05 names filesystem persistence explicitly.
These constraints are treated as recorded Authority direction, and the
recommendations below validate them against the architecture corpus
rather than re-opening them.

## Repository evidence

`~/dev/lattice` exists with a Go-standard `.gitignore` (Go binaries, test
profiles, `go.work` exclusion — the community Golang template). No
`go.mod`, no source, no vendored dependencies: repository created,
implementation not commenced.

## Governing architecture (authoritative)

```text
ADR-0140  Canonical Lattice Object Schema (contract authority)
ADR-0141  Governance Framework Implementation Form
ADR-0142  Distributed Fabric Foundations (topology-agnostic; standalone)
ADR-0143  Node And Mesh Membership Model
ADR-0144  Placement Policy Framework
ADR-0139  Relationship Storage Representation and Aggregates
ACA-10    Resolution Failure Doctrine (fail-closed; degrade-with-identifiability)
PSU-002   Concurrency, Versioning, Record Mutation (Record Versioning L311;
          Concurrency Control L367; Mutability L256; Transactions L124)
PSU-006   Persistence Runtime Registries Storage
PSU-007   Reference Resolution Knowledge Lifecycle
ECOS-F-09 Tranche A Readiness Baseline (ready-state set)
```

# 2. PD-01 — Implementation Language Selection

## Recommendation

```text
GO
```

## Validation against recorded constraint

WP-03 (Go Module Bootstrap) and the repository `.gitignore` (community
Golang template) both record Go. **Validated — no conflict.**

## Rationale (architecture-grounded)

1. **Contract-first fit.** ADR-0140 makes the canonical object schema the
   ratified contract surface, with contracts derived mechanically from
   responsibility tables (Determinations 2–7). Go's explicit struct types
   and interface-satisfaction model give a direct, verifiable mapping
   from contract to code; schema drift is caught at compile time.
2. **Fail-closed discipline.** Go's explicit error returns (no hidden
   exceptions) make failure paths visible at every call site — directly
   serving the ACA-10 doctrine that uncertainty is never interpreted as
   success and degradation is always explicitly identifiable (D-5).
3. **Standalone operation.** Go compiles to a single static binary with
   no runtime dependency — matching ADR-0142's doctrine that Lattice is
   a peer fabric that runs standalone and integrates via contracts, and
   the feasibility report's standalone-buildability posture.
4. **Concurrency model.** Goroutines and channels suit the fabric
   participation model (leases, advertisements, background lifecycle
   machinery in later tranches) without introducing an actor framework
   or external runtime.
5. **Cross-platform deployment.** GOOS/GOARCH cross-compilation supports
   the topology-agnostic deployment doctrine (ADR-0142) without build
   infrastructure.
6. **Independence.** The choice is Lattice's own: Go is not Chorais's or
   Chord's language, and no coupling to their stacks is created.

## Caveats recorded for implementation

- Module path requires the VCS remote (currently unestablished) —
  recorded as a WP-03 bootstrap decision point.
- `interface{}`/`any` discipline: contract types must be concrete;
  polymorphism enters only through declared interfaces (participants,
  providers), mirroring the polymorphic-participant doctrine at the
  contract level, not as untyped maps.
- Error-type taxonomy should be established in WP-02 so fail-closed vs
  degrade outcomes are type-distinguishable from the first record.

# 3. PD-02 — Storage & Persistence Selection

## Recommendation

```text
FILESYSTEM PERSISTENCE PROVIDER (embedded; no external database)
```

## Validation against recorded constraint

WP-05 (Filesystem Persistence Provider) records the choice.
**Validated — no conflict.**

## Rationale (architecture-grounded)

1. **Tier-1 durability without external dependency.** ADR-0140/operational
   doctrine tier persistence by consequence of loss; Tier 1 (Assertions,
   Relationships, Collections, governance metadata, provenance) must
   persist. An append-only/journaled filesystem layout satisfies Tier-1
   durability for the Tranche A surface while keeping the binary
   standalone (no database server to operate).
2. **Provider boundary preserves optionality.** WP-05 establishes a
   persistence **provider** interface; the filesystem implementation is
   the first conformant provider, not the storage doctrine. A future
   embedded storage engine or remote store can be introduced behind the
   same contract without architectural amendment (PSU-006 storage
   discipline is advisory-position, not technology-mandating).
3. **Canonical records only.** Per ADR-0139, Relationship Aggregates are
   derived material — the provider persists canonical records;
   aggregates, if ever built, are rebuilt material, never source files
   of truth.
4. **Concurrency posture.** PSU-002's concurrency/versioning/transaction
   positions (Record Versioning L311; Concurrency Control L367;
   Mutability L256; Transactions L124) bind the provider design:
   versioned records, explicit concurrency control, mutability only
   where the record class permits. Initial filesystem posture: a single
   logical store with serialised writes (single-writer discipline) and
   immutable versioned record files — sufficient for the assertion
   persistence path and honest to the doctrine without premature
   distributed machinery.

## Caveats recorded for implementation

- Durability semantics (fsync policy, journal layout) are WP-05 design
  decisions, recorded in the WP's own record; the provider must make
  its durability guarantees explicit and testable.
- No deletion: archive/dark-tier doctrine (CAND-0143 lineage) is out of
  Tranche A scope, but the provider must not offer an unguarded destroy
  path — records are superseded/versioned, not silently expunged.

# 4. PD-03 — Runtime & Deployment Strategy

## Recommendation

```text
SINGLE STATIC BINARY — STANDALONE PROCESS, LOCAL-FIRST
```

## Rationale (architecture-grounded)

1. **Standalone by doctrine.** ADR-0142: Lattice runs standalone; fabric
   integration is contract-based and later. Tranche A deploys a
   single-node lattice: one process, local filesystem store,
   configuration-file driven.
2. **No orchestrator, no container requirement initially.** Deployment
   selection is explicitly deferred by the direction ("Runtime & Deployment
   Strategy" is a recommendation, not a build). The strategy records:
   binary + config + data directory; process supervision left to the
   host (systemd/user agent); containerisation permitted later without
   architecture impact (topology-agnostic doctrine).
3. **No mesh runtime.** Mesh, federation, placement and recovery are
   excluded until the assertion persistence path is proven — so the
   runtime surface is intentionally minimal: start, persist, serve
   record operations, stop cleanly.
4. **Identity posture.** PSU-004 identity/authn positions are advisory;
   Tranche A runs with a local, explicitly-flagged minimal identity
   posture (records carry attribution fields per schema; no network
   authn). Flagged as a platform-doctrine observation (FC-15), not a
   blocker.

# 5. PD-04 — Testing & Verification Strategy

## Recommendation

```text
CONTRACT-FIRST, TABLE-DRIVEN, INVARIANTS-AS-TESTS (NATIVE `go test`)
```

## Rationale (architecture-grounded)

1. **Contracts are the test oracle.** ADR-0140 contracts are derived
   mechanically from responsibility tables (WP-04); WP-07 validates
   generated types against those tables. Golden-file tests pin
   serialisation form (Determination 7) so schema drift is a test
   failure, not a silent change.
2. **Invariants as tests.** The doctrine's invariants become executable:
   records never confer authority (ADR-0141 AF-04); no semantic
   partitions (ADR-0144 anti-partition invariant — recorded now,
   enforced when placement arrives); fail-closed vs degrade outcomes
   type-distinguishable and never conflated (ACA-10 D-5).
3. **Table-driven determinism.** Native `go test`, no external test
   framework, deterministic fixtures per work package — matching the
   programme's serial-commissioning discipline (WP sequencing).
4. **Integration is end-to-end on the persistence path.** WP-08 executes
   the full assertion lifecycle (create → persist → read back →
   re-read after restart) against a real filesystem store in a temp
   directory — no mocked persistence in the integration tier.
5. **Results recorded.** Test results are recorded per ECOS-F Tranche A
   governance (results directory defined in the Opening Preparation
   Record), so WP-08 output is evidence, not console noise.

# 6. PD-05 — Development Workflow Strategy

## Recommendation

```text
TRUNK-BASED, SERIAL WORK PACKAGES, GOVERNANCE-LINKED COMMITS
```

## Rationale (architecture-grounded)

1. **Serial commissioning discipline.** ECOS-F architecture used serial
   single-candidate commissioning; implementation mirrors it: WP-01…08
   execute in order, each closing with its own record before the next
   opens.
2. **Trunk-based with short-lived branches.** Single main branch; each
   work package lands as one reviewable change-set referencing its WP ID
   and its governing records (ADR-0140, PSU-002…). No long-lived
   feature branches in a single-implementer tranche.
3. **Generation gate.** WP-04's generated contracts are committed
   artefacts; the workflow requires that regeneration is deterministic
   (regenerate → diff → must be empty). Non-deterministic generation is
   a defect, not a convenience.
4. **Governance linkage without coupling.** Implementation commits
   reference ECOS-F governance records by path+locator; the Lattice
   repository carries no `.fugue` machinery — governance records live in
   the ECOS-F history root. Lattice code remains independent of Chorais
   and Chord codebases.
5. **Definition of done per WP.** Code + tests + WP record + updated
   charter progress note; no WP closes with failing or skipped tests.

# 7. Decision Summary

| Decision | Recommendation | Constraint source | Validation |
|---|---|---|---|
| PD-01 | Go | WP-03; repo .gitignore | Validated, no conflict |
| PD-02 | Filesystem persistence provider (embedded) | WP-05 | Validated, no conflict |
| PD-03 | Single static binary, standalone, local-first | ADR-0142 doctrine | Consistent |
| PD-04 | Contract-first table-driven testing, `go test` | WP-07/WP-08; ADR-0140 | Consistent |
| PD-05 | Trunk-based, serial WPs, governance-linked commits | Programme discipline | Consistent |

Open decision points recorded (resolved in bootstrap, not architecture):

```text
TSD-1  Go module path — requires VCS remote (WP-03 bootstrap decision)
TSD-2  Identity posture for Tranche A — minimal local posture flagged
       to platform-doctrine observation (FC-15); no network authn
TSD-3  Provider durability semantics (fsync/journal layout) — WP-05
       design decision, recorded in the WP record
```

None of the three is an architecture concern; all are implementation
decisions within ratified doctrine.

# 8. Explicit Non-Transfer Statement

No technology decision in this report selects or constrains technology
for Chorais or Chord. Lattice's stack is independent; only governance
lineage (ECOS-F authority acts, ADR estate, tranche discipline) is
shared. Where Chorais is Go-based, that coincidence carries no
implication for shared libraries, shared services or shared runtimes;
Lattice shares no build, module or deployment surface with Chorais or
Chord.

## End Of Technology Selection Analysis Report
