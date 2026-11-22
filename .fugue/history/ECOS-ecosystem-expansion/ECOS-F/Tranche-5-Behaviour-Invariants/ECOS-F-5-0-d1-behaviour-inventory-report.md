# ECOS-F:5:0 — D-1 Behaviour Inventory Report

## Status

Submitted for Authority Acceptance Review (Commission S-1; AC-1..AC-4).

## 1. Method

The behaviour inventory was derived from the approved ECOS-F:5 charter
(`ECOS-F/ECOS-F-5-charter-revision-package/ECOS-F-5-charter.md` —
Behaviour Surface, Scope, Work-Unit Structure, CP-2 boundary), the
ratified work-package table (P-01 D-4, `ECOS-F-P-01-programme-completion-planning/D4-remaining-work-breakdown.md`), the owning
ADRs in `docs/adr/`, and the IA-05 implementation-architecture record
(`implementation-architecture/IA-05-understanding-and-evaluation-contract.md`).
No behaviour was invented beyond the chartered set; the inventory
reconciles to charter scope exactly (AC-2, AC-4). No implementation
was performed (AC-17, AC-21); the realised model in the `lattice`
repository was read but not modified.

Inherited corpus position verified against repository truth at
execution time:

```text
lattice:contracts/register.yaml           revision 11
lattice:contracts/families/               fa-knowledge · fb-governance-
                                          trust-bridge · fc-lifecycle-
                                          preservation · fd-discovery-
                                          exchange · fe-observation ·
                                          ff-evolution-maturity-dissonance
                                          · post-ratification-fabric
lattice:internal/contract/gen/            generated contract surface
lattice:internal/store/{fs,sqlite,postgres}  certified providers
lattice:tests/fixtures/generated/         401 fixtures + index
                                          (402 files; 0 orphans)
lattice:cmd/{certify,conformance,registergen,restartcheck}
```

## 2. The Authoritative Behaviour Inventory

Nine inventory entries: eight chartered behaviours (B-1..B-7, B-12)
plus the X-12 consumption behaviours (routed destination ECOS-F:5:3).
This inventory is the execution baseline for ECOS-F:5:1..5:5 and the
expansion basis of CP-2 C-1.

### INV-B-1 — Layer-2 Semantic-Invariant Evaluation Engine

```text
Owning authority       ECOS-F:5 (charter Scope §Layer-2 Invariant
                       Engine); evaluation posture owned by the G-7
                       Layer-2 Validation Posture Amendment act
Owning ADR lineage     ADR-0140 D-5 (layer architecture) as amended
                       by G-7; invariant corpus authority = Register
                       Revision 11 (per-class invariants, INV-N
                       rules, owning-determination citations)
Evaluation surface     the 259 registered invariants across 42
                       implemented classes (contracts/register.yaml +
                       contracts/families/*.yaml), evaluated at
                       layer 2 over contract-conformant records
Consuming surfaces     every other behaviour (B-2..B-7, X-12 consume
                       engine outcomes); ECOS-F:5:1 is the
                       implementation work unit
Acceptance evidence    per-family evaluation evidence; dark/negative
                       suites PASS (CP-2 C-2); routed items enforced
                       within the engine (M3-3; CP-2 C-1); engine
                       outcomes propose only — never decide (C-5/C-6)
Work-unit destination  ECOS-F:5:1
```

### INV-B-2 — Fact-Status Ladder Evaluation Semantics

```text
Owning authority       ECOS-F:5 (ladder evaluation semantics only);
                       ladder decisions remain with governance (L3)
Owning ADR lineage     ADR-0117 (Fact Status and Behaviour Profiles);
                       B-2 doctrine: engines propose, governance
                       decides
Evaluation surface     challenge / review / promotion / demotion
                       evaluation semantics over realised fact-status
                       surfaces (FB governance-trust-bridge family;
                       fact-status fields per register)
Consuming surfaces     governance consumes proposals (ADR-0124, L3);
                       ECOS-F:7 consumes ladder outcomes through the
                       evolution pipeline and mesh re-evaluation
                       (gated G-6) — per the OG-3 reconciliation
                       (Charter Approval Determination, Finding
                       AP-F-4)
Acceptance evidence    ladder evaluation suites incl. negative paths;
                       no governance outcome granted by evaluation
                       (CP-2 C-2, C-7; AC-13)
Work-unit destination  ECOS-F:5:2
```

### INV-B-3 — Relationship Lifecycle & Acceptance-State Behaviour

```text
Owning authority       ECOS-F:5
Owning ADR lineage     ADR-0118 (Relationship Model) · ADR-0119
                       (Relationship Vocabulary) · ADR-0120
                       (Relationship Storage Representation)
Evaluation surface     relationship lifecycle transitions and
                       acceptance-state evaluation over realised
                       relationship records (FA-RELATIONSHIP and
                       related register classes)
Consuming surfaces     B-1 engine outcomes; B-4 collection semantics
                       (relationships as reference edges); ECOS-F:6
                       discovery consumes relationship surfaces
                       (entry dependency, not F:5 work)
Acceptance evidence    relationship behaviour suites incl. invalid
                       transition rejection (CP-2 C-2); reference
                       semantics designed against the recorded
                       untyped-reference posture (RA-2 / OBS-V-01-B)
Work-unit destination  ECOS-F:5:2
```

### INV-B-4 — Collection Membership, Boundary, Split, Merge Behaviour

```text
Owning authority       ECOS-F:5
Owning ADR lineage     ADR-0125 (Collection Model); doctrine:
                       collections are reference sets, not partitions
Evaluation surface     membership evaluation, boundary semantics,
                       split and merge evaluation over realised
                       collection classes (register FA family)
Consuming surfaces     B-1 engine; B-7 visibility propagation over
                       collection membership; ECOS-F:6/7 downstream
Acceptance evidence    collection behaviour suites incl. boundary
                       violations and invalid merge/split paths
                       (CP-2 C-2)
Work-unit destination  ECOS-F:5:2
```

### INV-B-5 — Lifecycle State Machines (F-C Semantics)

```text
Owning authority       ECOS-F:5
Owning ADR lineage     ADR-0136 (Knowledge Lifecycle and Storage
                       Tiering); ratified note: field-level semantics
                       already derived
Evaluation surface     lifecycle state-machine evaluation (F-C
                       semantics realised) over realised lifecycle
                       classes (FC family)
Consuming surfaces     B-1 engine; B-6/B-7 (lifecycle state conditions
                       trust/visibility evaluation); X-12 estate
                       vitality/retention/decay consumption
Acceptance evidence    state-machine suites incl. illegal-transition
                       and terminal-state paths (CP-2 C-2)
Work-unit destination  ECOS-F:5:2
```

### INV-B-6 — Trust Evaluation

```text
Owning authority       ECOS-F:5
Owning ADR lineage     ADR-0134 (Federation Trust and Governance
                       Alignment Model) D3–D4; doctrine: fail-closed
                       at use, event-bound, never cached
Evaluation surface     trust evaluation at use over realised trust
                       surfaces (FB family); hard behavioural
                       invariant — no trust-value caching anywhere
Consuming surfaces     B-7 (visibility consumes trust posture);
                       X-12 estate-policy consumption; governance
                       (L3) owns trust grants — evaluation proposes
Acceptance evidence    adversarial fail-closed suites; never-cached
                       evidence under CP-2 C-6/C-7 (AC-14)
Work-unit destination  ECOS-F:5:3
```

### INV-B-7 — Visibility Evaluation & Propagation

```text
Owning authority       ECOS-F:5
Owning ADR lineage     ADR-0133 (Visibility Model); doctrine:
                       evaluation at access, no visibility-path
                       caching
Evaluation surface     visibility evaluation and propagation at
                       access over realised visibility surfaces
Consuming surfaces     B-4 (collection membership), B-6 (trust
                       posture input), X-12; governance (L3) owns
                       visibility grants — evaluation proposes
Acceptance evidence    propagation suites; evaluation-at-access and
                       no-path-caching evidence (CP-2 C-6/C-7;
                       AC-15)
Work-unit destination  ECOS-F:5:3
```

### INV-B-12 — Engram Construction Boundary (Non-Mutation Invariant)

```text
Owning authority       ECOS-F:5 (adopted as an engine invariant)
Owning ADR lineage     IA-05-AC8 (Engram Construction Boundary —
                       Understanding Results and Engrams remain
                       distinct; a separate Engram Construction
                       stage; the Understanding Provider does not
                       directly create persisted Engrams) and
                       IA-05-AC9 (Non-Mutation Principle —
                       understanding execution does not directly
                       mutate assertions, relationships, engrams,
                       confidence, trust, relationship strengths,
                       decay or preference values)
Evaluation surface     an engine-level invariant binding every
                       behaviour surface: canonical knowledge is
                       never mutated by evaluation
Consuming surfaces     all behaviours (cross-cutting); the Engram
                       Construction stage itself remains future work
                       (B-10 / ECOS-F:8, gated G-4) — F:5 adopts the
                       boundary, not the construction capability
Acceptance evidence    non-mutation invariant evidence (CP-2 C-7;
                       AC-11); behaviour surfaces demonstrably
                       read-only over canonical knowledge
Work-unit destination  ECOS-F:5:1 (adoption at engine level;
                       re-evidenced per family at 5:2/5:3)
```

### INV-X-12 — Estate Policy Pack Consumption Behaviours

```text
Owning authority       ECOS-F:5 (consumption behaviours only); the
                       X-12 Estate Policy Pack Disposition Review
                       authority act records: INCLUDED IN ECOS-F:5
                       SCOPE, destination ECOS-F:5:3, disposition
                       ACCEPTED
Owning ADR lineage     the accepted X-12 disposition (recorded
                       authority act) within the ECOS-F estate-
                       policy lineage; consumed by trust/visibility
                       evaluation per the disposition's basis
Evaluation surface     estate vitality, retention and decay policy
                       consumed by trust (B-6) and visibility (B-7)
                       evaluation surfaces
Consuming surfaces     B-6/B-7; governance (L3) retains all policy
                       grants
Acceptance evidence    consumption suites within the 5:3 family
                       evidence; CP-2 C-1 inventory expanded
                       accordingly (per the disposition annotation)
Work-unit destination  ECOS-F:5:3
```

## 3. Inventory Reconciliation

| Chartered item | Inventory entry | Work unit | Charter trace |
|---|---|---|---|
| B-1 | INV-B-1 | 5:1 | Scope §Layer-2 Invariant Engine; M3-1 |
| B-2 | INV-B-2 | 5:2 | Scope §Knowledge-Object Family Behaviours; M3-2 |
| B-3 | INV-B-3 | 5:2 | same |
| B-4 | INV-B-4 | 5:2 | same |
| B-5 | INV-B-5 | 5:2 | same |
| B-6 | INV-B-6 | 5:3 | Scope §Trust & Visibility Behaviours; M3-2 |
| B-7 | INV-B-7 | 5:3 | same |
| B-12 | INV-B-12 | 5:1 (+re-evidence 5:2/5:3) | Scope §Engram Boundary Invariant |
| X-12 | INV-X-12 | 5:3 | X-12 Disposition (recorded act) |

Reconciliation result: 9/9 chartered items represented; 0 fabricated
behaviours; 0 partially positioned items (AC-2, AC-4). Excluded items
B-8..B-11, B-13 remain with their ratified tranches (F:6, F:7, F:8,
F:12; charter Exclusions E-7..E-10) and are deliberately not
inventoried.

## 4. Out-of-Scope Acknowledgement

The inventory records — without resolution — that behaviour design in
5:1..5:3 must operate against three recorded structural postures
(OBS-V-01-A/B/C; see D-4) and one admission-boundary question
(OBS-V-01-D; reconciled in D-3). These are design inputs, not
behaviours, and carry no inventory entries.

## 5. Disposition

**Behaviour Inventory — COMPLETE.** The inventory is submitted as the
execution baseline for ECOS-F:5:1 and the CP-2 C-1 expansion basis.
