# ECOS-F:4:V-01 — D-2 Composition & Hierarchy Stability Assessment

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective and Method (AC-6, AC-7, AC-8, AC-9)

The review question: do independently valid records remain valid when composed into realistic object graphs? Passing individual class validation alone is insufficient.

Two-pronged method:

1. **Static reference-graph analysis** over register `typed_targets` for all realised classes, executed on the isolated session copy (`tmp_v01_graph.py`, `/tmp/ecos-f-4-v01/lattice-copy`). All 42 realised classes were analysed; no sampling.
2. **Empirical composite admission testing**: an 8-document composition corpus (`/tmp/ecos-f-4-v01/composite/`) was admitted through the real validator (throwaway driver `cmd/validate/main.go` against the throwaway copy, module `github.com/chorais/lattice`). The repository was untouched.

## 2. Typed-Reference Graph Structure (AC-7)

- Nodes: 42 realised classes. FABRIC-FF-A carries no typed references and stands outside the typed graph by design.
- Edge instances (class × field × target): **124**. Distinct directed edges: **98**.

Edge-form census (124 instances across 74 typed-target fields):

| Form | Instances |
|---|---|
| `RecordReferenceSet` · zero-or-more | 64 |
| `RecordReference` · exactly-one | 38 |
| `RecordReferenceSet` · exactly-one | 6 |
| `RecordReference` · zero-or-more | 11 |
| `RecordReference` · zero-or-one | 3 |
| `RecordReferenceSet` · two-or-more | 2 |

51 of the 74 typed-target fields are non-`exactly-one`.

### 2.1 Components

The typed-reference graph is **not fully connected** — 4 components over 42 nodes:

| Component | Size | Membership |
|---|---|---|
| C0 | 33 | FA (7, all but FA-LENS), FD (6), FE (3), FF (7), FC (10), plus FB-GOVERNANCE-RECORDS (reached via the FE-HEALTH → FB-GOVERNANCE-RECORDS typed edge) |
| C1 | 6 | FB bridge classes: FB-ALIGNMENT-RECORD, FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS, FB-BRIDGE-LATTICE-AGREEMENT, FB-BRIDGE-PER-LEG-POSTURE-RECORDS, FB-TRUST-EVENT-RECORDS, FB-TRUST-POSTURE-RECORD (linked to other families only through untyped Identifier-bearing references) |
| C2 | 2 | FABRIC-FF-C → FABRIC-FF-B (the ratified FABRIC typed-target surface) |
| C3 | 1 | FA-LENS (its Vocabulary field is an untyped `RecordReferenceSet`) |

FABRIC-FF-A is targeted by 0 edges. This connectivity structure is a property of the ratified register, not a generator defect; recorded as OBS-V-01-A (D-8 §3).

### 2.2 Cycles, Self-Loops and Recursion Hazards (AC-9)

- Self-loops (5): FA-ASSERTION, FA-ENGRAM, FA-RELATIONSHIP, FD-DISCOVERY-CONTEXT-RECORDS, FD-RANKING-SELECTION-RECORDS.
- Multi-node strongly connected components (2): {FA-ENGRAM, FA-RELATIONSHIP, FA-UNDERSTANDING-EVENT} and {FD-DISCOVERY-RESULT-RECORDS, FD-RANKING-SELECTION-RECORDS}. Cross-record cycles are therefore expressible.
- **Within-document recursion is impossible**: IR-3 prohibits reference embedding inside referenced records. This is enforced (`E-REF-TYPING`) and empirically evidenced — the composite document embedding a referenced record inline was **REJECT**ed.
- Recursive-hazard verdict: cycles can exist only across records, never within a document; no unbounded in-document recursion path exists.

### 2.3 Roots, Leaves and Reachability

- In-degree 0 (nothing references them; 14): FA-LENS, FA-RELATIONSHIP-AGGREGATE, FABRIC-FF-C, FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS, FB-BRIDGE-PER-LEG-POSTURE-RECORDS, FC-DARK-TIER-DELETION-RECORDS, FC-SNAPSHOT-LAYER-RECORDS, FD-DISTRIBUTED-DISCOVERY-RECORDS, FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS, FE-AGGREGATE-OBSERVATION-RECORDS, FE-HEALTH-RECORDS, FF-DISSONANCE-CANDIDATE, FF-EVOLUTION-CANDIDATE, FF-MATURITY-CANDIDATE.
- Out-degree 0 (reference nothing; 11): FA-COLLECTION, FA-LENS, FA-PERSPECTIVE, FABRIC-FF-B, FB-ALIGNMENT-RECORD, FB-BRIDGE-LATTICE-AGREEMENT, FB-GOVERNANCE-RECORDS, FB-TRUST-POSTURE-RECORD, FC-RECOVERY-OUTCOME-RECORDS, FC-RETENTION-ENFORCEMENT-RECORDS, FC-VERIFICATION-GATE-RECORDS.

These are legitimate root/leaf records: admission is per-record at layer 1, so a record is not required to participate in the typed graph.

- Reverse reachability: 27 of 42 classes transitively reach FA-ASSERTION; 15 do not (FA-COLLECTION, FA-LENS, FA-PERSPECTIVE, FABRIC-FF-B, FABRIC-FF-C, the 6 FB bridge classes, FC-RECOVERY-OUTCOME, FC-RETENTION-ENFORCEMENT, FC-VERIFICATION-GATE). No orphan-structure defect arises from this: reachability is a domain property of the ratified reference network, not a correctness requirement.

### 2.4 Untyped Reference Surfaces (AC-8)

9 registered fields are `RecordReference`/`RecordReferenceSet` **without** `typed_targets`, so runtime validation accepts any target class for them:

- FA-RELATIONSHIP-AGGREGATE — "Linked Artefact Reference"
- FA-LENS — "Vocabulary"
- FA-UNDERSTANDING-EVENT — "External Context"
- FD-DISCOVERY-CONTEXT-RECORDS — "Root Request", "Discovery Request Reference", "Materialisations"
- Two further FD classes — "Request Linkage" (3 instances)

The validator enforces target restriction only when `len(TypedTargets) > 0` (`validateReference`, gen file L1686–1735). This is register-ratified (the register declares no targets for these fields) and therefore faithful; recorded as OBS-V-01-B (D-8 §3).

## 3. Empirical Composite Verification (AC-6, AC-7, AC-10)

Eight documents admitted through the real validator:

| Document | Composition exercised | Outcome |
|---|---|---|
| comp-assertion / comp-engram / comp-perspective / comp-relationship / comp-understanding-event | Multi-record cross-referenced graphs, including the mutual cycles FA-RELATIONSHIP ↔ FA-ENGRAM and FA-UNDERSTANDING-EVENT ↔ FA-ENGRAM, and multi-hop reference chains | **ADMIT** (6 documents) |
| comp-dangling | Reference to a ghost identifier absent from the store | **ADMIT** — layer-1 boundary: schema validation is not governance resolution (ADR-0140 D-5). Recorded as OBS-V-01-D (D-8 §3) |
| comp-embedding | Referenced record embedded inline | **REJECT** — `E-REF-TYPING` (IR-3) |
| comp-wrong-type | Typed reference to a non-permitted target class | **REJECT** — `E-REF-TYPING` (IR-4) |

Compositional verdict: the realised population forms structurally coherent object graphs. Cycle-bearing, multi-hop and self-referential compositions admit correctly; prohibited compositions are rejected with the correct error class.

### 3.1 Effective-Multiplicity Nuance (AC-8, recorded)

`RecordReference` + `zero-or-more` (11 instances) is effectively capped at zero-or-one by type shape: the validator rejects a YAML sequence under `RecordReference` (`E-REF-TYPING`, "reference must be a mapping, got sequence"). `RecordReferenceSet` is the list form. This is faithful to the register's type vocabulary (the register itself pairs the two types this way) and is recorded as OBS-V-01-C (D-8 §3) so the nuance is visible to future derivation work.

## 4. Findings Summary

- 0 orphan structures, 0 impossible graphs, 0 unstable compositions, 0 in-document recursive hazards.
- 3 observations recorded (graph connectivity structure; untyped reference surfaces; effective multiplicity cap) — all register-ratified properties, none defects.
- 1 boundary observation recorded (dangling identifier admitted at layer 1) — designed posture per ADR-0140 D-5, flagged for ECOS-F:5 awareness.

## 5. Acceptance Criteria Dispositions

| AC | Requirement | Disposition |
|---|---|---|
| AC-6 | Composition analysis executed | PASS — empirical 8-document corpus through the real validator |
| AC-7 | Reference-network analysis executed | PASS — full 42-node / 124-edge graph analysis |
| AC-8 | Hierarchy-construction analysis executed | PASS — components, roots, leaves, untyped surfaces |
| AC-9 | Recursive-risk analysis executed | PASS — SCCs and self-loops identified; in-document recursion structurally impossible and empirically rejected |
| AC-10 | Findings evidenced | PASS — all findings above carry machine-checkable provenance |

## 6. Completion-Statement Contribution

Composition and hierarchy stability is established both statically (complete graph analysis) and empirically (live composite admission through the certified validator). This assessment feeds D-8.
