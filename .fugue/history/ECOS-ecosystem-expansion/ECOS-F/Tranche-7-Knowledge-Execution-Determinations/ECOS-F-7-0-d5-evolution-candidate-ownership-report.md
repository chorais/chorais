# ECOS-F:7:0
# D-5 Evolution Candidate Ownership Report (S-5 / A-5)

## Status

Deliverable of ECOS-F:7:0 Tranche Establishment & Planning Validation.
Operationalisation of the approved WI-6 determination (CA-3) and
validation of the :7/:9 boundary. Planning only.

## WI-6 Operationalisation (AC-8)

The Authority determined (CA-3, ECOS-F:7 Charter Approval
Determination):

```text
Evolution-Candidate Lifecycle Record Ownership  -> ECOS-F:7, under IS-4
Lifecycle Services / Stimulus / Scheduling /
Projection Machinery                            -> ECOS-F:9
```

Operationalised for execution:

```text
:7 owns (candidate RECORD plane):
  - candidate artefact schema semantics (generation inputs, assessment
    state, proposal linkage, provenance)
  - candidate lifecycle STATE as recorded data (generated, assessed,
    proposed, determined, re-entered)
  - candidate persistence via the certified Store seam
  - candidate re-entry semantics through the ordinary pipeline
    (ADR-C09)
  - certification of all of the above (CP4-C7)

:9 owns (candidate SERVICE plane):
  - machinery that MOVES work: stimulus delivery, scheduling,
    projections, distributed execution of pipeline stages
  - any runtime/infrastructure concern about WHEN or WHERE candidate
    processing happens

Rule of separation (testable):
  :7 defines WHAT a candidate is and WHAT states it may hold.
  :9 defines HOW and WHEN candidate processing is executed.
  A :7 work unit must never implement stimulus/scheduling/projection
  machinery; a :9 work unit must never redefine candidate record
  semantics.
```

## :7 / :9 Boundary Validation (AC-9)

```text
Charter basis   EX-3 excludes Distributed Discovery, Stimulus,
                Scheduling and Runtime Lifecycle Services from :7;
                CA-3 assigns candidate record ownership to :7.

Conflict check  None. IS-4 (flows) and EX-3 (services) are
                complementary under the WHAT/HOW rule above. The
                lifecycle-state machinery a candidate needs to exist
                as a record is knowledge-model; the machinery that
                triggers and schedules its processing is runtime.

Residual risk   Low. The single historical ambiguity (R-01 OR-1) is
                resolved by CA-3. Watch-item: "re-evaluation" could
                drift toward scheduling language in implementation;
                D-2 WS-5 wording ("foundations") and the EX-3 register
                bound this — foundations define the re-evaluation
                semantics; distributed re-evaluation execution is :9.
```

## Boundary Preservation Mechanisms (for future work units)

```text
1. Every :7 work unit charter carries the EX-3 exclusion verbatim.
2. Candidate state transitions are data operations (Store seam), not
   service invocations — no scheduling primitive may appear in :7
   code.
3. Certification (CP4-C7) tests candidate RECORD semantics only;
   any distributed-execution test belongs to :9 certification.
4. Dark-path coverage (future :7:4-class corpus) includes a
   boundary test asserting candidate processing works WITHOUT any
   lifecycle service present (single-process, per :6 provider
   harness precedent).
```

## Completion

S-5 executed; AC-8 and AC-9 satisfied; D-5 complete. WI-6
operationalised; :7/:9 boundary preserved by construction. ECOS-F:7
remains in planning mode; all thirteen standing pauses remain unlifted.
