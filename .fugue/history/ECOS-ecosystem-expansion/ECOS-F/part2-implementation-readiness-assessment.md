# ECOS-F

## Part 2 Implementation Readiness Assessment

### Lattice Implementation

Status: Planning artefact produced under **ACA-03** (ECOS-F Part 2 Planning Initiation), fulfilling **ACA-03.11**.

Nature: Planning document. Authorised by ACA-03.4/03.5. Creates no architecture, amends no ADR, reopens no PSU, selects no product, vendor, framework or library, assigns no ownership, closes no concern, opens no tranche.

---

# Inputs Consumed

## Authoritative (per ACA-03.1/03.2)

```text
PSU-001 … PSU-008
Shared Understanding corpus (F:1 … F:12, N-series)
Ratified ADR corpus (ADR-0115 onwards), particularly
  ADR-0115  RegistryHub canonical definitions
  ADR-0120/0126/0129/0136/0137/0138/0139
  ADR-0140  Contract And Conformance Foundation (IR-1..IR-8, F-4)
  ADR-0141  Governance Act Model (F7-FC2 platform phase)
  ADR-0142  Distributed Fabric Foundations
  ADR-0143  Node And Mesh Membership Model
  ADR-0144  Placement Policy Framework
ACA-02 recorded clarifications and determinations
```

## Planning-grade assessments consumed as recorded evidence

```text
ECOS-F-07  Second Implementation Feasibility Assessment
           (IA-01..IA-08, PA-01..PA-05, FCA-04..FCA-07)
           — verdict: IMPLEMENTATION READY WITH PLATFORM
             DECISIONS PENDING
ECOS-F-08  Platform Architecture Readiness Report
           (Areas 1..10) — advisory, non-authoritative;
           verdict: programme commissioning READY WITH
           CONDITIONS (Conditions 1..7)
```

ECOS-F-08's classifications are adopted into this assessment as planning input, not as authority. Where this assessment adopts an ECOS-F-08 judgement it is marked *(adopted, advisory)*.

---

# 1. Implementation Scope (ACA-03.10 / ACA-03.11)

## 1.1 In Scope — Part 2 (Lattice Implementation)

Capability scope derives from ECOS-F-07 IA-02; criticality from ECOS-F-08 Area 1 *(adopted, advisory)*.

```text
CRITICAL — first build (Tranche A)
  Contract conformance and verification tooling
  Canonical serialisation (Y-1..Y-7 enforcement, D-10
    fixture derivation)
  Storage and record persistence (contract-grade and
    lifecycle records; Tier-1 tiers; identity/reference
    integrity per ADR-0120/0136)
  Governance execution and validation as recording
    (act model, record classes, matter lifecycle —
    ADR-0141 D-3/D-4; human-governance posture; automation
    disabled per ECOS-F-08 Condition 4)
  Minimal identity posture — attribution-as-references
    (AR-1) day one; authn/issuance machinery deferred
  ADR-0140 F-4 field-level contract register — FIRST work
    item, generation-from-ratified-records only
    (ECOS-F-08 Conditions 2 and R-N4)

IMPORTANT — early waves
  Lifecycle scheduling (minimal signal computation;
    snapshot schedules)
  Search / graph traversal and the discovery pipeline
    (second wave; provenance-complete per R-1..R-5;
    fail-closed default)
  Observability (minimal; metric semantics are doctrine
    once metrics exist — ADR-0138)

STAGED — distributed operation
  Messaging / eventing (recorded-act propagation,
    subscription delivery ADR-0137 D11)   → Tranche B
  Distributed coordination (leases, failure detection,
    discovery wiring)                      → Tranche B
  Membership machinery (ADR-0143)         → Tranche B
  Placement enforcement (policy evaluation over closed
    typed input space; execution machinery per ADR-0144)
                                           → Tranche C
  Knowledge movement                       → Tranche C
  Sleep / dormancy                         → Tranche B-era
  Preservation and recovery (exact ordering, fail-closed
    partials, never-recomputes — ADR-0139) → built early,
                                             tested constantly
  Distributed discovery and advertisement → Tranche B
  Exchange and federation seams           → Tranche D
    (boundary only until F11-OQ2 venue decision)
```

## 1.2 Deferred

```text
AI orchestration platform (P-11) — understanding layer is
  conditional; event/engram contracts reserve the seam
Full identity issuance/authn machinery — follows the
  F10-OQ1 venue decision or a recorded interim posture
Search index optimisation (P-04) — defer until discovery
  performance demands it
Observability stack selection (P-10) — start minimal
Secrets/KMS, backup signing/encryption (P-09) —
  hash-verification-only backups are doctrine-compliant
  for the first build
Governance automation — disabled in first build;
  record model remains automation-ready (R-H4 mitigation)
Deployment topology finalisation (P-12) — single-node
  first; topology-invariance testing (C-2) starts in
  Tranche A so deferral is safe
```

## 1.3 Exploratory (not implementation scope)

```text
ED-29  Registry Family Federation — active, non-blocker
       (ACA-02.17 / ACA-03.9)
ED-30  Identity / Locator / Discovery Expression —
       active, non-blocker
ED-31  Stimulus, Reinforcement, Memory Telemetry —
       active, non-blocker
F6-FC1 understanding supply-side (strategies/providers)
       — greenfield by design; contracts only in Part 2
F4-OQ4 (Paradigm), F10-FC4 (autonomous placement),
F10-FC9 (distributed understanding meshes),
CAND-0144-NQ1 (drift standards) — RC exploratory set;
       dormant per FCA-06 and ECOS-F-08 Area 7
F10-FC5, F10-FC7, F12-FC1..FC6, F4-FC4/F5-FC8 (Chord,
       DX) — dormant pending their recorded triggers

Part 3 (Content Provider Architecture) — not commenced
       by ACA-03.13; no preserved concern maps to it
       today (ECOS-F-08 Area 7); formed when surfaced.
```

---

# 2. Implementation Boundaries (ACA-03.11)

Settled positions planning shall respect (ACA-03.6/03.7):

```text
RegistryHub is a behavioural contract / registry access
  surface / resolution surface / projection surface —
  NOT a storage implementation (ACA-02.4..ACA-02.8).
  Storage, hydration, runtime and language are free;
  the behavioural obligations are the contract.

References are identity-carrying artefacts participating
  in lifecycle and traversal (ACA-02.9/02.10 — payload
  and status reconciled). References never embed;
  typed references only (ADR-0140 IR-3/IR-4/IR-5).

Identity-oriented resolution (Core) and discovery-
  oriented candidate construction (Discovery) are
  independent, coexisting concerns (ACA-02.11/02.12).

Persistence conforms to substrate ownership and
  stewardship boundaries (ACA-03.7).

Knowledge degradation and discovery degradation are
  separate concerns (ACA-02.15).

Membership machinery never assigns, locates, hydrates,
  caches or replicates knowledge (ADR-0143).
  Placement evidence informs; it never decides
  (ADR-0144). Governance validation is strictly separate
  from schema validation: conformant ≠ authorised.

Evaluation-at-access with no caching on the visibility
  path (C-7). Canonical-wins on record conflict (C-5).
  Recovery: exact ordering, fail-closed partials,
  never-recomputes (C-11, ADR-0139).

Non-reopening posture: no PSU, ratified ADR, ACA-02
  determination or resolved reconciliation finding may
  be reopened absent material implementation evidence
  (ACA-03.6). New concerns discovered during build are
  recorded and routed to authority acts, not absorbed
  (ECOS-F-08 Condition 6).
```

Implementation surfaces with complete hand-offs (ECOS-F-08 Area 3): governance execution, membership and lifecycle, advertisement, knowledge movement, records and schema (pending F-4 sequencing), preservation and recovery, understanding contracts, observability and health. Flagged surfaces carried into Section 6: placement (risky by design — no ratified syntax), discovery wiring (ambiguity risk), identity (split ownership until F10-OQ1), exchange (incomplete, corpus-owned via F11-OQ2).

---

# 3. Dependency Ordering (ACA-03.10)

```text
FIRST (decisions, not code)
  P-01  storage engine            ─┐
  P-05  governance policy FORM    │ must be decided
        (representation only)      │ before Tranche A
  P-15  serialisation tooling     │ begins
  P-08  minimal identity posture ─┘
        (ECOS-F-08 Area 4 sequencing correction, adopted)

THEN (first work item of Tranche A)
  F-4 field-level contract register — mechanically
  generated from ratified records (ADR-0140 D-2/D-3),
  never hand-authored (R-N4 mitigation)

Tranche A internal order
  conformance/serialisation tooling → record persistence
  → governance recording → minimal attribution →
  topology-invariance test harness (C-2, Condition 7) →
  recovery sequencer (built early, tested constantly)

Tranche B depends on
  Tranche A + P-03 (messaging), P-13 (transports/
  discovery wiring), P-08 full (identity) — the identity
  gate resolves via F10-OQ1 venue decision or a recorded
  interim provisioning posture (permitted by ADR-0142)

Tranche C depends on
  Tranche B + P-06 (placement policy representation and
  engine), P-07 (scheduler/queues)
  Staging option *(adopted, advisory)*: placement can
  debut as on-demand evaluation; the continuous loop is
  a later step — partially parallelisable with late
  Tranche B work

Tranche D depends on
  Tranche B + P-16 (agreed fabric contracts) + the
  F11-OQ2 agreement-artefact venue decision + successive
  authority acts for the cross-mesh governance family

Parallelisable
  discovery pipeline (second wave) can proceed
  engine-neutral while Tranche B machinery builds;
  observability minimal build is independent
```

---

# 4. Tranche Structure (ACA-03.10 / ACA-03.11)

The ECOS-F-07 FCA-06 tranche structure (A→B→C→D) is **validated** by ECOS-F-08 Area 8 *(adopted, advisory)*: ordering viable; dependency assumptions hold with one correction; begin with Tranche A — conditional. This assessment records the validated structure; **no tranche is opened** (opening remains a separate authority act via the tranche process).

## Tranche A — Contract And Governance Foundation

```text
Objective     contract-grade foundation: F-4 register
              (first work item), canonical serialisation
              conformance, record persistence, governance
              recording (human posture), minimal
              attribution, recovery sequencer, topology-
              invariance harness
Dependencies  NONE architectural (all doctrine ratified:
              ADR-0140/0141)
Gates         P-01/P-05-representation/P-15 (+minimal P-08)
              decided first (ECOS-F-08 Conditions 1, 3)
              Governance automation disabled (Condition 4)
              Seams-reservation checklist adopted at build
              time (Condition 5)
              C-2 testing starts here, not Tranche B
              (Condition 7)
Milestone     a single-estate, record-centric core in which
              every artefact persists as a contract-grade
              or lifecycle record with recorded governance
```

## Tranche B — Fabric Participation

```text
Objective     membership (ADR-0143), messaging/eventing
              (ADR-0137), distributed coordination,
              discovery wiring, sleep/dormancy
Dependencies  Tranche A + P-03/P-13/P-08(full)
Gates         F10-OQ1 venue decision OR recorded interim
              identity provisioning posture
              Topology-invariance property already testable
              from Tranche A
Milestone     the core participates in a mesh without
              semantic change (C-2 holds under test)
```

## Tranche C — Placement And Knowledge Movement

```text
Objective     placement policy representation + engine
              (ADR-0144), knowledge movement triggers and
              integrity, scheduler/queues
Dependencies  Tranche B + P-06/P-07
Gates         C-8 enforcement-by-construction: the policy
              input space is a closed typed surface
              (allowed inputs only; prohibited inputs
              unrepresentable)
              Largest single platform design task — no
              ratified syntax by design (ADR-0144);
              representation is invented at platform level
              within ratified semantics
Milestone     placement evaluation consumes exactly the
              allowed inputs; decisions recorded as acts
```

## Tranche D — Federation And Cross-Mesh

```text
Objective     exchange boundary realisation, agreed fabric
              contracts, cross-mesh governance family
Dependencies  Tranche B + P-16
Gates         F11-OQ2 agreement-artefact venue decision
              (flagged 3× in the ratified corpus)
              Successive authority acts for the cross-mesh
              governance family
Milestone     cross-estate interoperability at the XB
              boundary with provenance floor intact
```

## Standalone-core clarification *(adopted, advisory)*

The single-estate knowledge/store/discovery/preservation build sits inside Tranche A plus the standalone waves and does **not** require Tranche B. Tranche B exists only for distributed operation.

---

# 5. Technology Decision Inventory (ACA-03.10 / ACA-03.11)

P-01..P-16 from ECOS-F-07 PA-04, classified by ECOS-F-08 Area 4 *(adopted, advisory)*. This inventory determines **timing and dependencies only** — it selects nothing.

## Must decide before Tranche A begins

```text
P-01  Storage engine
      Everything persists through it. C-5 (references-
      never-embeddings, canonical-wins) and C-11 (ordered
      recovery) are the hard filters. Highest leverage of
      all sixteen.
P-05  Governance policy representation (FORM only)
      The form/content split (IN-2) needs a concrete form;
      record classes are contract-grade from the first
      act. Runtime engine may stage.
P-15  Serialisation tooling
      Canonical profile enforcement + mechanical fixture
      derivation (D-10) is Tranche A's verification
      backbone.
P-08  Identity posture — MINIMAL form
      Attribution-as-references must exist day one.
```

## Must decide before scale (by tranche gate)

```text
P-02  Graph/traversal technology        — before scale
      (discovery + aggregate rebuild are scale-critical)
P-03  Messaging/eventing                — Tranche B
P-06  Placement policy representation   — Tranche C
      + engine                          (largest platform
                                        design task;
                                        consumes P-01/P-03
                                        outcomes)
P-07  Scheduler/queue technology        — Tranche B/C
P-13  Transports/discovery wiring       — Tranche B
      (per-deployment invariant: ≥1 mode with no
      broadcast dependence)
P-14  Governance deployment form (F7-FC2) — before
      multi-actor/multi-node; C-14 binds the choice
P-16  Agreed fabric contracts           — Tranche D
P-08  Identity — FULL decision          — Tranche B
```

## Can defer

```text
P-12  Deployment topology — single-node first; safe only
      if C-2 topology-invariance testing starts
      immediately (Tranche A)
P-04  Search index — defer → pure optimisation
P-10  Observability stack — start minimal
P-09  Secrets/KMS, backup signing/encryption — decide
      before any estate policy requires encrypted backups
P-11  AI orchestration platform — defer; seam reserved
```

**Decision ownership note:** per FCA-01 discipline, this assessment assigns no owners. Decision-making authority for P-items rests with the Authority through its normal acts; ECOS-F-08 Area 10's authority-act candidates (A-1..A-5) are recorded as advisory pointers only.

---

# 6. Critical Dependencies (ACA-03.11)

```text
CD-1  F-4 field-level contract register (ADR-0140) —
      THE gating prerequisite (ECOS-F-07 IA-03/FF-D
      verified absent). First work item of Tranche A;
      generation-from-ratified-records only.

CD-2  Pre-Tranche-A platform decisions P-01/P-05-form/
      P-15 (+minimal P-08). Without them, record
      persistence and governance recording cannot start.

CD-3  F10-OQ1 identity issuance venue — Tranche B gate;
      resolves via venue decision or a recorded interim
      provisioning posture.

CD-4  F11-OQ2 agreement-artefact venue — Tranche D gate.
      Flagged three times in the ratified corpus; Tranche D
      cannot start without it.

CD-5  Ownership recording for unowned items (F12-OQ1,
      F12-OQ4, F6-OQ1, CAND-0144-NQ1, F7-OQ1 destination)
      — silent ownership drift is the recorded failure
      mode; one authority act records them. Sequencing-
      relevant, not architecturally overdue.

CD-6  Copilot independent challenge review of ECOS-F-08 —
      outstanding per that report's non-authority
      statement; should precede tranche opening as the
      recorded independent check on the readiness basis.

CD-7  Venue decision for F10-FC8 (RegistryHub shared
      ecosystem fabric) must LEAD the build recommendation
      so the GOV-venue half and the Lattice-Implementation
      build half do not drift (ECOS-F-08 Area 7).
```

---

# 7. Delivery Risks (ACA-03.11)

From ECOS-F-07 IA-07, dispositioned by ECOS-F-08 Area 6 *(adopted, advisory)*:

```text
R-H1  Distributed coordination mechanics — TRUE; the
      dominant implementation risk. Membership standing,
      availability and ADR-0129's conjunction depend on
      unratified mechanics behaving exactly per invariant.
R-H2  F-4 register as gate — TRUE, partly overstated in
      kind. Mechanical derivation is low-risk; the real
      risk is sequencing/scope creep. Mitigation:
      register is generated, never hand-authored.
R-H3  Placement execution machinery — TRUE; partially
      stageable (on-demand evaluation first; continuous
      loop later). Risk concentrates in input discipline
      (C-8), enforceable by construction.
R-H4  Governance automation boundary — TRUE but
      deferrable; design constraint (automation-ready
      record model) while automation is disabled. Becomes
      live the moment automation is enabled.
R-M1  Ad-hoc platform decisions — retired to the extent
      this assessment's inventory (Section 5) is adopted.
R-M2  Serialisation discipline erosion — cheaply
      mitigated: negative fixtures for Y-3 violations
      (ADR-0140 R-2) + generation-not-authoring.
R-M3  Evaluation-at-access memoisation — keep the
      visibility path structurally cache-free.
R-M4  Aggregate rebuild determinism — overstated for
      single-node first build; true at Tranche C+ scale
      (ADR-0144 D-5 doctrine).
R-M5  Sleep pause/resume correctness — overstated
      standalone; enters the test suite at Tranche B.
```

New implementation-grade risks recorded by ECOS-F-08 Area 6 (carried into planning):

```text
R-N1  Record-history growth — governance history is never
      pruned by design; retention/archival mechanics are
      unowned. Estate policy + storage planning before
      governance volume becomes a cost problem.
R-N2  Schema evolution of contract-grade records — no
      ratified wire-version/evolution doctrine; the first
      contract-grade migration will be invented. Early
      estate policy + tooling answer needed.
R-N3  Time semantics — acts, leases, lifecycle signals
      and review-age all depend on time; distributed
      clock skew/ordering unowned by design. Record a
      posture (monotonic sources, event-time vs
      observation-time) before leases exist (Tranche B).
R-N4  Register-corpus drift — the Canonical Contract
      Register is derivative (RP-01); generation-only +
      reconciliation checks.
R-N5  Human-factor recording discipline — tooling must
      make recording the default path.
```

---

# 8. Success Criteria (ACA-03.10)

```text
Behavioural Validation
  Every capability behaves per ratified doctrine:
  evaluation-at-access with no visibility-path caching;
  canonical-wins conflict resolution; degrade-or-suspend,
  replay-preferred; exact-order fail-closed recovery that
  never recomputes; fail-closed discovery denial as the
  default path; membership state discipline with no
  silent transitions; placement consuming exactly the
  closed typed input space. Conformance suites are
  mechanically derived (D-10) — the corpus's invariant
  density is only real if it is tested.

Architectural Conformance
  RegistryHub satisfied as behavioural contract across
  storage/hydration/runtime/language variation
  (ACA-02.4..8). References as identity-carrying
  artefacts, never embeddings (IR-3/IR-4). Semantic
  invariance under topology change (C-2) positively
  verified, from Tranche A onward. Governance validation
  separate from schema validation (conformant ≠
  authorised). Placement evidence informs, never decides.
  No seams foreclosed: provenance classes, XB boundary,
  vestigial trust/bridge/exchange classes present from
  the first build.

Operational Readiness
  A single-estate core deployable and operable
  standalone (degenerate case) before distributed
  machinery; recovery rehearsed and observable in
  partial states; health metrics (if built) honour
  ADR-0138 prohibitions; recording is the default
  operator path (R-N5).

Implementation Completion
  Part 2 is complete when the Tranche A..D milestone set
  is met under the recorded gates, all P-items have been
  decided through authority acts at their recorded
  timings, and every new concern discovered during build
  has been recorded and routed to authority rather than
  absorbed (ECOS-F-08 Condition 6).
```

---

# 9. Readiness Determination

```text
ECOS-F Part 2 (Lattice Implementation):

  PLANNING READY
  IMPLEMENTATION NOT YET COMMENCED

Basis:
  - Architecture complete and stable; Part 1 authority-
    and design-complete (ACA-02).
  - Feasibility assessed (ECOS-F-07): IMPLEMENTATION
    READY WITH PLATFORM DECISIONS PENDING; no IA-08 gap.
  - Platform readiness assessed (ECOS-F-08): READY WITH
    CONDITIONS 1..7 — all satisfiable without
    architectural change; all recorded here as gates.
  - Tranche structure A..D validated with the pre-
    Tranche-A decision correction.
  - Exploration streams ED-29/30/31 active and
    non-blocking (ACA-03.9).
```

## Conditions carried into planning (ECOS-F-08 Area 9, adopted)

```text
1  P-01 / P-05-representation / P-15 (+ minimal P-08)
   decided before Tranche A begins
2  F-4 register production is the first Tranche A work
   item — generated, never hand-authored
3  Recorded identity posture (attribution-as-references)
   before multi-actor governance operates
4  Governance automation disabled in the first
   implementation
5  Seams-reservation checklist adopted at build time
6  Serial authority discipline preserved in the programme
   charter — no doctrine created, no dispositions
   reopened, no concern ownership transferred; new
   concerns routed to authority acts
7  Topology-invariance testing (C-2) starts in Tranche A
```

## Sequencing-relevant authority questions before tranche opening

```text
Commissioning decision for ECOS-F-Lattice-Implementation
  (ECOS-F-08 A-5; this assessment supplies the evidence)
Pre-Tranche-A platform decisions (P-01/P-05-form/P-15/
  minimal P-08)
Copilot independent challenge review of ECOS-F-08 (CD-6)
Ownership recording for unowned items (CD-5)
F10-OQ1 venue or recorded interim identity posture (CD-3,
  needed before Tranche B)
F11-OQ2 venue (CD-4, needed before Tranche D)
```

---

# Non-Authority Statement

```text
This assessment is a planning artefact under ACA-03.5.

It creates no architecture, amends no ADR, reopens no
PSU, reopens no reconciliation finding, assigns no
ownership, closes no concern, opens no tranche, and
selects no product, vendor, framework, library or
technology.

All P-item classifications are timing/dependency
determinations, not selections. ECOS-F-08 content is
adopted as advisory planning input and is marked as
such where load-bearing.

Implementation commencement and tranche opening require
separate authority acts. Programme registry and state
domains are untouched by this assessment (ACA-03
directs no tranche-state transition).
```
