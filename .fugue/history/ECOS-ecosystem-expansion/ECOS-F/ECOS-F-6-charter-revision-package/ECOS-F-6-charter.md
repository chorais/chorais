# ECOS-F:6
# Discovery & Query
# Charter (Redraft)

## Status

**APPROVED — OPEN (ACTIVE TRANCHE).**

(Opening executed by the ECOS-F:6 Opening Determination authority act
(`ECOS-F-6-opening-determination-authority-act.md`) — see the
post-issuance annotations below.)

> Charter redraft produced under the ECOS-F:6:C-01 Charter Evaluation
> commission (which expressly authorises "evaluate and, where
> required, redraft"). This redraft implements the evaluation
> resolutions recorded in `ECOS-F-6-charter-evaluation-d1..d8` and
> supersedes the candidate draft
> `Tranche-5-Behaviour-Invariants/SUCCESSOR_TRANCHE_CHARTER.md` for
> approval consideration only. It does NOT create, open, approve or
> authorise a tranche. It remains draft material until explicitly
> approved by the Authority (ECOS-F:6 Charter Approval Determination),
> which may amend or replace it entirely — in particular the two
> scope dispositions proposed herein (Scoped Runtime Invocation
> Surface; Scoped Read-Path Enumeration) are executor
> recommendations reserved for Authority disposal, recorded here as
> proposals, not grants. Note: ECOS-F:7 (Knowledge Execution) also
holds M-3 as an entry dependency; the choice of successor is the
Authority's alone.

> Post-issuance annotation (2026-11-20): this charter was APPROVED by
> the ECOS-F:6 Charter Approval Determination authority act, which
> adopted the two scope dispositions formerly proposed herein —
> Condition C-2 (Scoped Runtime Invocation Surface) CLOSED BY
> AUTHORITY DISPOSITION, scope INCLUDED within ECOS-F:6 authority;
> Condition C-3 (Scoped Read-Path Enumeration) CLOSED BY AUTHORITY
> DISPOSITION with the ownership boundary Read-Path Enumeration
> Required For Query → ECOS-F:6 / General Enumeration Capability →
> ECOS-F:11. M-4 and CP-3 (CP3-C1..C-8) APPROVED; C-4A..C-4E
> ACCEPTED; all conditions-matrix entries CLOSED. The draft reservation
> above is therefore discharged: the proposed dispositions are now
> authority grants, not executor recommendations. ECOS-F:6 remains
> NOT OPENED — approval does not open the tranche, grant execution
> authority or commission work. Next authority activity: ECOS-F:6
> Opening Determination.
>
> Post-issuance annotation (opening, 2026-11-20): ECOS-F:6 was
> OPENED by the ECOS-F:6 Opening Determination authority act —
> findings O6-1..O6-6 (Charter APPROVED; Readiness SATISFIED; M-4
> ESTABLISHED; CP-3 ESTABLISHED; Successor Inputs SATISFIED;
> Governance Posture VERIFIED); programme state transitioned
> ECOS-F OPEN · INTER-TRANCHE → ECOS-F OPEN · ACTIVE-TRANCHE with
> ECOS-F:6 as the active tranche; inherited position Register
> Revision 11, CP-1 ACHIEVED, CP-2 ACHIEVED, M-3 ACHIEVED,
> Independent Validation PASSED, Provider/Restart Equivalence
> VERIFIED; opening constraints C-1..C-10 binding; no work unit
> commissioned by the act — planning and commissioning activity for
> ECOS-F:6:0 authorised, with a separate ECOS-F:6:0 Commissioning
> Authority Act required. Next authority activity: ECOS-F:6:0
> Commissioning Authority Act.

---

# Authority Basis

```text
Ratified roadmap            ECOS-F:P-01 acceptance determination;
                            D-6 T3 (ECOS-F:6 Discovery & Query Engine;
                            M-4 "discoverable and queryable" — IA-04
                            conformance, discovery pipeline on
                            realised records; CP-3 discovery/query
                            conformance suite)
Ratified tranche structure  P-01 D-5 ECOS-F:6 row (scope B-8, B-9,
                            P-9, O-11 partial; acceptance boundary
                            "IA-04 contract conformance; discovery
                            records round-trip through realised
                            persistence; canonical ordering tests")
Readiness determination     ECOS-F:6:R-01 ACCEPTED & CLOSED;
                            OUTCOME B (READY WITH CONDITIONS);
                            conditions C-1..C-3 ADOPTED as binding
                            charter-evaluation obligations; C-4
                            RECORDED as advisory
Charter evaluation          ECOS-F:6:C-01 (this redraft's producing
                            commission); resolutions in
                            ECOS-F-6-charter-evaluation-d1..d8
Entry state                 ECOS-F:5 CLOSED — CP-2 ACHIEVED,
                            M-3 ACHIEVED, Independent Validation
                            PASSED (V-01), Repository Truth VERIFIED
```

# Charter Classification

| Item | Value |
|---|---|
| Programme | ECOS-F |
| Tranche | ECOS-F:6 |
| Working Title | Discovery & Query |
| Type | Behaviour realisation (discovery/query over realised records) |
| Milestone | M-4 — Discoverable & Queryable |
| Certification Boundary | CP-3 — Discovery & Query Certification |
| Depends On | ECOS-F:4, ECOS-F:5 (both closed) |
| Opens Tranche | No — opening requires a separate Opening Determination authority act |
| Status | DRAFT — NOT APPROVED — NOT OPENED |

# Programme Alignment

ECOS-F:6 occupies the T3 position in the ratified roadmap, succeeding
ECOS-F:5 (T2, closed at M-3/CP-2). Its purpose is to convert the
executable semantics delivered by ECOS-F:5 into a discoverable and
queryable knowledge surface. It precedes M-5 (end ECOS-F:7) in the
milestone ladder. The parallel option for ECOS-F:11 (AM-3) is
untouched by this charter: ECOS-F:11 remains NOT OPENED and its
OP-1/OP-2/OP-4/OP-5 surfaces remain routed there.

# Layer Architecture (ADR-0140 D-5, as amended by G-7)

```text
Layer-1  realised model — Register Revision 11 (43 classes,
         426 fields, 259 invariants), generated contracts, fixtures,
         CP-1 certification. UNCHANGED and untouchable input.
Layer-2  semantic evaluation — the ECOS-F:5 executable-semantics
         estate: layer-2 invariant engine (B-1), family behaviours
         (B-2..B-5), trust (B-6), visibility (B-7), non-mutation
         boundary (B-12), X-12 consumption. ECOS-F:6 adds discovery
         (B-8) and query (B-9) to this layer, consuming the existing
         behaviours at runtime.
Governance  remains wholly outside layer-2: Schema ≠ Governance;
         Engines Propose, Governance Decides. Discovery and query
         evaluate, propose and observe; they never grant.
```

# Behaviour Surface (Discovery & Query)

```text
B-8  Discovery — pipeline execution over realised records: discovery
     record production, round-trip through realised persistence,
     visibility-gated discovery, deterministic canonical ordering.
B-9  Query — the IA-04 query contract (§1–18) executed over realised
     records within the Scoped Read-Path Enumeration boundary:
     non-procedural query contract (§1–2); registry vs knowledge
     query semantics (§3, §16–17); evaluation context (§4); filter
     algebra (§5); operator set (§6); sorting and multi-level
     sorting (§13); result shapes (§15); query validation (§18).
```

Executable-behaviour posture (ECOS-F:5 precedent, binding):
Behaviour = Executable Runtime Code + Executable Tests +
Repository-Truth Evidence. A behaviour description is not a
behaviour; a behaviour exists only when runtime code executes it.

# Purpose

Make the realised knowledge discoverable and queryable through
executing runtime behaviour — without regressing the realised model,
the CP-1 floor, the CP-2 estate, the behavioural corpus posture, any
governance boundary, or any standing pause.

# Objectives

1. Implement discovery behaviour (B-8) as executable runtime code
   over realised records.
2. Implement query behaviour (B-9) as executable runtime code
   conforming to the IA-04 query contract.
3. Deliver the scoped runtime invocation surface through which B-8
   and B-9 execute at runtime (subject to Authority disposal of the
   C-2 disposition).
4. Deliver the scoped read-path enumeration surface query evaluation
   requires (subject to Authority disposal of the C-3 disposition).
5. Extend the behavioural corpus with discovery/query fixtures and
   hold the corpus posture (0 orphans, determinism, traceability).
6. Achieve M-4 and execute CP-3; preserve CP-1 and CP-2 floors.

# Scope

## Included

### Discovery Behaviour (B-8)

Discovery pipeline execution over realised records via the layer-2
substrate; discovery records round-trip through realised persistence;
visibility-gated discovery honouring B-7 at runtime (Visibility
Evaluated At Access); deterministic canonical ordering.

### Query Behaviour (B-9)

IA-04 §1–18 conformance as executable behaviour, including query
validation rejecting invalid queries (fail-closed); evaluation within
the Scoped Read-Path Enumeration boundary; result shapes and sorting
per the contract.

### Scoped Runtime Invocation Surface (C-2 disposition proposal — subject to Authority disposal)

The discovery and query runtime invocation surface: the entry points
through which B-8 and B-9 execute at runtime, plus only those runtime
consumption paths M-4 requires (visibility-gated discovery, trust
posture, semantic evaluation over realised records). `cmd/lattice` is
the declared placeholder (SI-1); its discovery/query portion may be
realised under this scope. Explicitly NOT included: general invocation
wiring for behaviours beyond what discovery/query consumes (exclusions
E-2, E-3).

### Scoped Read-Path Enumeration (C-3 disposition proposal — subject to Authority disposal)

The minimal, deterministic, ordered, read-only enumeration capability
over realised persisted records that query evaluation requires.
Read-only; no mutation semantics; canonical ordering satisfied within
query evaluation, not via store indexing. OP-1/OP-2/OP-4/OP-5 remain
excluded (E-4).

### Behavioural Corpus Expansion

Discovery/query fixtures (positive, negative, boundary, dark-path,
fail-closed, ambiguity) added to the behavioural corpus; index
integrity; zero fixture orphans; Rule → Code → Test → Fixture →
Outcome traceability complete. Optional strengthening: kind-complete
corpus coverage (SI-2) is a recorded certification-quality opportunity
and may be executed if commissioned — it is not required for CP-3 and
its absence is not a deficiency.

### Certification (CP-3)

Discovery & Query Certification per the boundary below, executed once
at the tranche's certification work unit under discovery-only
authority.

### Closing Truth Inspection

Closing repository-truth inspection per the ECOS-F:5:5 + V-01 pattern:
complete, non-sampled; every claim claim→repository verified;
documentation never counted as implementation.

## Excluded

```text
E-1  Any modification of the realised 43-class model, Register
     Revision 11 content, layer-1 contracts, fixtures or generated
     artefacts (layer-1 unchanged).
E-2  Production invocation wiring for B-2 residual (evolution-pipeline
     and mesh re-evaluation consumption) and B-11 → ECOS-F:7
     (G-6-gated, NOT OPENED).
E-3  Production invocation wiring for B-10 → ECOS-F:8 (G-4-gated,
     NOT OPENED); B-13 → ECOS-F:12 (G-8-gated).
E-4  OP-1 (update), OP-2 (delete), OP-4 (indexing), OP-5 (pagination)
     and any generalisation of enumeration beyond the query-evaluation
     requirement → ECOS-F:11 (O-1, NOT OPENED).
E-5  Distributed discovery execution → ECOS-F:9 (M-7). ECOS-F:6
     delivers local/single-node discovery only.
E-6  Synaptic graph-traversal services (IA-09-AC6–AC9: degrees of
     separation, impact analysis, limits, cycle detection) — no
     ECOS-F:6 routing recorded; relationship behaviour realised at
     ECOS-F:5.
E-7  Understanding/engram surfaces (B-10, IA-05) → ECOS-F:8.
E-8  Knowledge evolution, determinations, record-status grants →
     ECOS-F:7 (G-3). Discovery and query never grant.
E-9  External API/DSL packaging, platform shape, authentication
     (PSU-004/PSU-001-gated), configuration and deployment forms →
     ECOS-F:10 and PSU-001-gated authority acts (P-9 packaging half).
E-10 Observation & health surfaces (O-11, F-E + ADR-0138 metrics) →
     ECOS-F:9 (depends discovery AND lifecycle); the D-5 "O-11
     partial" reference is positioned as routed, subject to Authority
     disposal.
E-11 Any migration of governance authority into layer-2 (Schema ≠
     Governance; Engines Propose, Governance Decides remain binding).
E-12 Any lift of the thirteen standing pauses.
```

# Successor Inputs Incorporation (SI-1..SI-6)

```text
SI-1  Invocation surface — owned by this charter (Scoped Runtime
      Invocation Surface); remainder routed (E-2, E-3).
SI-2  Kind-complete corpus — positioned explicitly (Included:
      Behavioural Corpus Expansion — optional strengthening).
SI-3  Recorded operational behaviours — SD-1 BINDING with the R-1
      PostgreSQL-availability precondition carried (Governance Notes;
      CP3-C6); OBS-V01-C remains recorded behaviour.
SI-4  Design inputs DI-1..DI-4 / OBS-V-01-A/B/C/F — mandatory inputs
      at every commission (Design Inputs below).
SI-5  Excluded behaviour destinations — honoured and made explicit
      (exclusions E-2..E-3, E-7..E-8).
SI-6  Methodology — EBR/FBR posture, coverage-gap discipline, fresh-
      execution equivalence, discovery-only certification carried
      (Governance Notes).
```

No successor input is silently dropped.

# Design Inputs (DI-1..DI-4)

Mandatory design inputs at every ECOS-F:6 commission (SI-4 carriage;
C-4D adopted):

```text
DI-1  OBS-V-01-A graph-separation constraints — acknowledged,
      preserved, never altered or reclassified.
DI-2  OBS-V-01-B untyped-reference posture — preserved.
DI-3  OBS-V-01-C multiplicity posture — honoured.
DI-4  OBS-V-01-F generator/store direct-test rule — BINDING: if
      `internal/contract/gen` or `internal/store` are modified,
      direct tests become mandatory. Live possibility under the
      Scoped Read-Path Enumeration; the rule is carried, not
      presumed inapplicable.
```

# Milestone M-4 — Discoverable & Queryable

### Ratified Core (adopted verbatim)

```text
P-01 D-6 roadmap, T3:
Milestone M-4: "discoverable and queryable" — IA-04 conformance,
discovery pipeline on realised records.
```

### Definition

M-4 is achieved when realised records become discoverable and
queryable through executing runtime behaviour — a discovery pipeline
(B-8) and a query capability (B-9) operating over the layer-2
semantics substrate established by ECOS-F:5 — without any regression
of the realised model, its certification posture, or any governance
boundary.

### Achievement Criteria

1. **M4-1** Discovery behaviour (B-8) executes over realised records
   via the layer-2 substrate; discovery records round-trip through
   realised persistence.
2. **M4-2** Query behaviour (B-9) executes within the Scoped
   Read-Path Enumeration boundary and conforms to the IA-04 query
   contract §1–18.
3. **M4-3** Discovery and query honour consumed behaviours at
   runtime: visibility-gated discovery, trust posture preserved;
   Engines Propose, Governance Decides intact; Trust Never Cached and
   Visibility Evaluated At Access hold on the consuming surface.
4. **M4-4** Negative and fail-closed suites PASS for discovery and
   query: invalid queries rejected per IA-04 §18; ambiguity handled
   fail-closed (VIS-CLASS-AMBIGUITY posture); canonical ordering
   deterministic.
5. **M4-5** Floors held: CP-1 battery and CP-2 behaviour corpus
   posture re-executed and PASS; Register Revision 11 unchanged;
   layer-1 unregressed.

### Relationship to M-3

M-3 (Semantics Executable — ACHIEVED) is the entry state of ECOS-F:6,
inherited not re-executed. M-4 converts executing semantics into
discoverable and queryable knowledge.

# Acceptance Boundary — CP-3

**CP-3 — Discovery & Query Certification.** Ratified seed (P-01 D-6
T3): "discovery/query conformance suite". The boundary is defined
here; it shall not be implied.

| ID | Component | Acceptance Evidence |
|---|---|---|
| C-1 | Discovery & query realisation completeness — B-8/B-9 implemented and evidenced; reconciliation to charter scope, IA-04 and the Scoped Read-Path Enumeration boundary | Per-surface realisation inventory; no behaviour accepted by assumption |
| C-2 | Semantic correctness — outcomes agree with the ratified models; invalid queries rejected per IA-04 §18; fail-closed per owning doctrine | Evaluation evidence; negative and dark-path suites PASS |
| C-3 | Behaviour corpus expansion — discovery/query fixtures; index integrity; zero orphans; full traceability | Fixture inventory reconciliation; index verification; traceability matrix |
| C-4 | Layer-boundary integrity — no governance or semantic authority in the schema layer; layer-1 unchanged; ADR-0140 D-5 preserved as amended by G-7 | Layer-1 byte-stability; boundary verification against the G-7 amendment act |
| C-5 | Structural floor revalidation — CP-1 battery re-executed PASS; CP-2 corpus posture preserved (0 orphans, determinism, prior families unregressed) | Fresh CP-1 battery PASS; corpus regression evidence |
| C-6 | Persistence, provider and restart stability — provider equivalence over discovery/query surfaces; SD-1 restart chain re-executed wherever store read semantics changed (mandatory, never assumed); R-1 precondition status recorded | Provider equivalence evidence; SD-1 restart per provider |
| C-7 | Runtime-governance evidence — no grant paths; Trust Never Cached; Visibility Evaluated At Access; visibility-gated discovery honoured; B-12 non-mutation preserved | Per-surface governance-boundary evidence |
| C-8 | Closing repository truth — complete non-sampled inspection; every claim supported by executable evidence; documentation never implementation; shadow-implementation search clean | Closing truth inspection report |

### Certification Expectations

```text
Executed once over the complete discovery/query population — no
sampling. Every component PASS; no abbreviation. CP-1 and CP-2 are
standing floors: any regression of either fails CP-3, no exception.
Certification under discovery-only authority (no implementation,
remediation or self-acceptance authority). Fresh execution only —
no prior result reused without re-verification. Evidence feeds the
ECOS-F:6 closure determination (CP-2 → 5:5 → V-01 pattern).
```

# Strong Acceptance Criteria

## Behaviour Realisation

```text
AC-1   Executable runtime code exists for B-8.
AC-2   Executable runtime code exists for B-9.
AC-3   Runtime entry points and invocation paths identified
       (Scoped Runtime Invocation Surface).
AC-4   Scoped Read-Path Enumeration implemented read-only.
AC-5   No specification-only, test-only or contract-only
       implementation accepted.
AC-6   Discovery records round-trip through realised persistence.
AC-7   Canonical ordering deterministic.
```

## Semantic Correctness

```text
AC-8   IA-04 §1–18 conformance evidenced per clause.
AC-9   Invalid queries rejected (fail-closed).
AC-10  Ambiguity handled fail-closed (VIS-CLASS-AMBIGUITY posture).
AC-11  Visibility-gated discovery executed and evidenced.
```

## Integration

```text
AC-12  Layer-2 substrate integration verified (B-1 evaluation engine,
       family behaviours consumed at runtime).
AC-13  Trust/visibility consumption verified against ECOS-F:5
       doctrines on the consuming surface.
AC-14  Cross-behaviour interaction verified.
```

## Corpus & Traceability

```text
AC-15  Positive, negative, boundary coverage exists for every
       chartered discovery/query surface.
AC-16  Dark-path and fail-closed coverage exists where applicable.
AC-17  Zero fixture orphans; index validated.
AC-18  Rule → Code → Test → Fixture → Outcome traceability complete.
AC-19  Coverage-gap discipline: Gap → Test → Re-run → Evidence
       Updated; no known uncovered branch certified.
```

## Floors & Boundaries

```text
AC-20  CP-1 battery re-executed PASS.
AC-21  CP-2 corpus posture preserved; prior behaviours unregressed.
AC-22  Register Revision 11 unchanged; layer-1 unchanged.
AC-23  ADR-0140 D-5 preserved as amended by G-7.
AC-24  No governance authority created (no grant paths).
AC-25  Trust Never Cached; Visibility Evaluated At Access.
AC-26  All thirteen standing pauses remain unlifted.
AC-27  Provider equivalence maintained; SD-1 re-executed on any
       store-semantics change; DI-4 direct tests where triggered.
```

## Certification & Closure

```text
AC-28  CP-3 executed in full (C-1..C-8 all PASS).
AC-29  M-4 achievement criteria M4-1..M4-5 dispositioned.
AC-30  Closing repository truth inspection completed, non-sampled.
AC-31  Repository truth: every behavioural claim maps to executable
       code and tests.
AC-32  Completion statement demonstrably true.
```

# Work-Unit Posture

Serial commissioning applies (SI-6; ECOS-F:5 precedent): this charter
binds no work units. Work units are designed, commissioned, executed
and accepted one at a time by separate authority acts after the
Opening Determination; no work unit self-accepts; recognition is not
commission. Expected posture (indicative only, non-binding): a
behavioural implementation unit or units, a corpus/conformance unit,
and a certification/closing-truth unit mirroring the ECOS-F:5:2..5:5
pattern.

# Completion Statement

ECOS-F:6 shall not be considered complete unless the following
statement is demonstrably true:

Discovery and query behaviours exist as executable runtime
implementations integrated with the ECOS-F:5 behavioural substrate and
execute through live runtime paths within the scoped invocation and
enumeration boundaries authorised by the Authority; discovery records
round-trip through realised persistence; query conforms to the IA-04
contract with invalid queries rejected and ambiguity fail-closed;
visibility gates discovery at access with no path caching and trust is
never cached; the behavioural corpus is extended, orphan-free,
deterministic and fully traceable; CP-1 and CP-2 floors are preserved
and CP-3 is executed in full; M-4 is achieved on evidence; repository
truth is established by non-sampled closing inspection; governance
authority remains separate from behavioural evaluation; and sufficient
evidence exists for the ECOS-F:6 closure determination.

# Constraints

```text
C-1  Register Revision 11 remains authoritative and unchanged.
C-2  CP-1 remains the certification floor; CP-2 the behavioural floor.
C-3  CP-3 remains the certification target.
C-4  All thirteen standing pauses remain unlifted.
C-5  Schema ≠ Governance remains binding.
C-6  Engines Propose, Governance Decides remains binding.
C-7  Discovery and query shall never grant trust, visibility, status
     or any governance outcome.
C-8  Repository truth supersedes implementation narrative.
C-9  Coverage claims without executable evidence are not accepted.
```

# Governance Notes

- **Serial commissioning.** Recognition is not commission; no work
  unit self-accepts. EBR/FBR executable-behaviour posture applies to
  every behaviour claim.
- **Doctrine retention (C-4E).** Trust Never Cached and Visibility
  Evaluated At Access are mandatory doctrines for any surface
  consuming trust or visibility behaviour (ECOS-F:5:3 precedent).
- **SD-1 / R-1 carriage (C-4C).** The SD-1 restart chain re-runs on
  every store-semantics change, never assumed (P-01 D-6 CP-n rule) —
  the Scoped Read-Path Enumeration may constitute such a change. The
  R-1 PostgreSQL-availability precondition carries forward as a
  standing verification precondition (SI-3).
- **G-3 / G-4 disposition plan (C-4B).** G-3 (record-status grant;
  gates ECOS-F:7/B-11) and G-4 (ADR-C01/C02 reconciliation; gates
  ECOS-F:8/B-10) remain owning-authority acts under P-CON-04. ECOS-F:6
  does not discharge them and presumes neither gate's outcome. Recorded
  as an Authority-facing planning note: RK-2 records ECOS-F:6 execution
  as the latest recorded window for G-3/G-4 discharge at latest.
- **Certified-surface authority (C-4A carriage / D-3).** CP-3
  establishes a new certified surface; the AD-ECOS-D-5-CS-01
  certified-surface authority requirement (P-01 D-6 gating table) is
  engaged — discharged by the owning authority, not by the executor or
  this charter.
- **Scope-disposal points.** Two scope dispositions in this charter are
  executor proposals reserved for Authority disposal at the ECOS-F:6:C-01
  Acceptance Determination and/or Charter Approval Determination:
  the Scoped Runtime Invocation Surface (C-2) and the Scoped Read-Path
  Enumeration (C-3). The O-11 routing (E-10) and the P-9 bounded
  positioning (E-9) are likewise subject to Authority amendment.
- **Lifecycle mode.** The ECOS-F:4/ECOS-F:5 direct-act precedents and
  their recorded input-contract deviations remain available to a future
  authority choosing lifecycle mode; standard fugue-tranche-open /
  fugue-reconcile remains the default expectation.

# Expected Outcome

At ECOS-F:6 closure: realised knowledge is discoverable and queryable
through executing, certified runtime behaviour; M-4 is achieved; CP-3
is achieved with CP-1/CP-2 preserved; the behavioural corpus carries
discovery/query coverage with full traceability; provider and restart
equivalence hold over the new surfaces; governance boundaries are
intact; and the Authority holds a complete, independently validatable
evidence estate — the same closure-quality posture ECOS-F:4 and
ECOS-F:5 achieved.

## End Of Charter (Redraft — DRAFT, NOT APPROVED, NOT OPENED)
