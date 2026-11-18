# ECOS-F

## Part 2 Platform Decision Position Assessment

### Pre-Act Assessment Of Proposed Authority Positions
### P-01 / P-05 / P-15 / P-08

Status: Assessment produced in response to the Authority's presentation of four proposed authority positions (P-01, P-05, P-15, P-08) as candidates for recording ahead of Tranche A opening consideration (per ACA-04 Deliverable 6 / Q4).

Nature: Assessment only. Records no authority, amends no ADR, closes no register item, opens no tranche, selects no technology, vendor or product. Recording the positions remains a separate authority act of the Authority.

Method: Each position is checked against the ratified corpus (ADRs, PSUs, Shared Understanding as consumed by ratified ADRs, ACA-02/03/04 determinations) for consistency, conflict and required refinement. Verdicts:

```text
CONSISTENT           recordable as proposed
CONSISTENT WITH      recordable with noted boundary
REFINEMENT           conditions that follow from
                     existing doctrine
CONFLICT             not recordable as proposed;
                     conflicts with ratified doctrine
```

---

# P-01 — Record Authoritative

## Verdict

```text
CONSISTENT WITH REFINEMENT
```

## Consistency Evidence

```text
1  "A relationship is knowledge" — corpus-verbatim.
   Relationships are first-class knowledge artefacts with
   independent lifecycle (PSU-007 follow-on findings;
   F:3.13/F:3.14 lineage; ADR-0121 composition). A
   relationship being a record, not infrastructure, is
   the settled position.

2  "Authoritative state reconstructible exclusively from
   persisted records" — already doctrine-adjacent via
   ADR-0139 D-8: aggregates restore LAST in the
   restoration sequence and are NEVER recovery inputs.
   Derived structures being non-authoritative is the
   ratified recovery posture.

3  The deletion invariant ("deletion of any graph, index
   or materialised view must not lose authoritative
   knowledge") matches F:12.11's optimisation integrity
   floor and ADR-0139's replay-first restoration.

4  Storage criteria (contract-grade persistence,
   reference integrity, ordered recovery, replay-first,
   versioned records, distributed scale) are exactly the
   C-5/C-11 filters ECOS-F-08 recorded for P-01, plus
   ADR-0140 contract grades, PSU-002 versioning and
   ADR-0142 scale. No criterion conflicts.

5  Governance artefacts as records — ADR-0141 LC-2/LC-3
   (all act classes contract-grade; current governance
   state is what current records record). References as
   records — ACA-02.9/.10 (identity-carrying artefacts).
   Both fit the proposed record list.
```

## Refinements (boundary conditions following from existing doctrine)

```text
R-1  Derived-never-governs. The proposal makes graphs/
     indexes/caches/materialised views derived artefacts.
     Two existing constraints extend to them:
     - C-7 (evaluation-at-access, no caching past the
       event): a derived structure must never become the
       evaluation path for visibility or authority
       decisions, or it functions as a cache on that
       path.
     - LC-3 analogue: no derived structure may be a
       source of governance or authority meaning —
       mirroring "storage never governs."
     Recommended wording: derived artefacts are
     reconstructible, non-authoritative, and excluded
     from visibility/authority evaluation paths.

R-2  F12-OQ2 adjacency. The open register item F12-OQ2
     (relationship aggregates as First-Class Artefacts vs
     Materialised Views vs Operational Optimisations)
     is disposition-relevant here: "graphs are derived
     views" leans toward the Materialised View/
     Operational Optimisation reading. The position may
     be recorded without closing F12-OQ2, but the act
     should state whether it dispositions that item or
     leaves it open — silent drift is the corpus's
     recorded failure mode.

R-3  "Distributed scale" as a first-build storage
     criterion should be read as scale-capability, not
     distributed operation: Tranche A is single-estate;
     distributed machinery is Tranche B+ (readiness
     assessment §1.1).
```

---

# P-05 — Governance Representation

## Verdict

```text
CONFLICT (PARTIAL)
```

The three-tier structure is consistent and valuable.
The retention position, as proposed, conflicts with
ratified doctrine and cannot be recorded without either
reformulation or a separate doctrine-amending act
(outside implementation planning per ACA-03.6).

## Consistent Elements

```text
1  Governance artefacts created only where governance
   concepts exist — matches the ADR-0141 act model:
   acts exist because they carry domain meaning
   (challenge, review, override, exception, retirement
   request, access grant/revocation are the form's act
   classes). The proposal's list is corpus-aligned.

2  Knowledge evolution (confidence, decay, perspective
   updates, engram evolution) belonging to artefact
   history rather than to governance activity —
   consistent with ACA-02.15 (knowledge degradation and
   governance are separate concerns) and with
   evaluation-at-access (C-7): computed state produces
   no records.

3  Governance events as signals — consistent with
   ADR-0137 D11 (recorded-act propagation, subscription
   delivery). Note: governance events are NOT stimuli
   (ED-31's subject matter); this position does not
   touch ED-31 ownership.
```

## Conflicts

```text
X-1  "Retention is policy-controlled. A Lattice may
     choose: No retained governance history / short /
     full / external retention."

     Conflicts with:
     - ADR-0141 LC-6: "policy history is governance
       history and is never pruned (F:12.11)."
     - ADR-0141 LC-3 + PA-02 C-6: per-act provenance,
       matter lifecycle, NEVER-PRUNED HISTORY, no state
       replay — a technology-neutral constraint on any
       platform, i.e. no storage design may make
       governance history prunable.
     - F:12.11 (consumed at ADR-0136/0141/0143-lineage):
       "Removing Governance History" is a NAMED INVALID
       OPTIMISATION — structural, not advisory.
     - ADR-0136 default (LC-2): contract-grade, never
       ephemeral.
     - Disposal doctrine (ADR-0143-lineage D-9/D-10;
       LC-4/ADR-0136 D9): disposal exists but is
       governance-authorised, exceptional and
       dark-recorded — it is not a retention-policy
       option a Lattice simply selects.

X-2  "Knowledge Lifecycle Events ... not governance
     activities."

     Conflicts with ADR-0141 LC-1/LC-2: lifecycle ACT
     records are THEMSELVES governance records of the
     acts (ADR-0136 D3/D4) and are contract-grade.
     Assertion revision and retirement are lifecycle
     ACTS and therefore governance-recorded. What is
     genuinely NOT a governance activity is evaluation-
     at-access computation (confidence decay computed at
     access emits no record) — the boundary is ACT vs
     COMPUTED STATE, not "governance vs knowledge."

X-3  "Events are mandatory. Retention is optional."

     If events are mandatory but retention optional,
     events cannot be authoritative — otherwise
     governance state could be replayed from events,
     which LC-3 prohibits ("current governance state is
     what current records record"; replaying or
     re-deriving governance state from stored records
     other than the records themselves is prohibited).
     Events must therefore be signals DERIVED FROM
     recorded acts (propagation per ADR-0137 D11),
     never an independent authoritative stream.
```

## Reconciled Formulation (for the Authority to adopt, amend or reject)

```text
1  Governance ACTIVITY scales with estate policy —
   doctrine already supports this: F:12.9 governance-
   optimised lattice profiles (Lightweight Knowledge,
   Deep Audit, Research) vary how MUCH governance
   occurs. A personal Lattice has little governance and
   therefore little governance history. This achieves
   the proposal's intent without violating retention
   doctrine.

2  Governance RECORDING never scales down: whatever
   governance activity occurs is recorded as
   contract-grade records and never pruned (LC-3/LC-6,
   C-6, F:12.11). No Lattice may choose "no retained
   governance history."

3  Retention policy controls ARCHIVAL MECHANICS only —
   tier placement, archival, snapshotting, external
   archival custody (ADR-0137 preservation doctrine:
   archive, rehydration, disposal acts; all recorded).

4  Restated tiers:
   - Artefact History = evaluation-at-access computed
     state (no records; C-7) PLUS discrete lifecycle
     acts, which are recorded per ADR-0136 D3/D4 as
     governance records of the acts.
   - Governance Artefacts = ADR-0141 act classes,
     created where governance concepts exist.
   - Governance Events = signals derived from recorded
     acts (ADR-0137 D11 propagation); never
     authoritative; never replayed as state.

5  Restated invariant:
   "Every governance-relevant ACT is recorded.
    Every recorded act is signallable.
    Computed state changes emit no records and no
    events."
```

If the Authority wishes to keep the original retention
position, that is a doctrine amendment to ADR-0141/F:12.11
consumption and requires its own authority act outside
Part 2 planning constraints (ACA-03.6).

---

# P-15 — Serialisation Tooling

## Verdict

```text
CONSISTENT WITH REFINEMENT
```

## Consistency Evidence

```text
1  Purpose (contract conformance, canonical
   representation, fixture generation, cross-
   implementation compatibility) matches ADR-0140 D-7
   (canonical YAML profile Y-1..Y-7) and D-10 (fixtures
   mechanically derivable; conformance suites) — the
   Tranche A verification backbone per ECOS-F-08 Area 1.

2  "Fixtures are external artefacts, not embedded in
   test code" — consistent with D-10 derivation and
   with schema ≠ serialisation (Y-2): fixtures are
   serialised contract instances, not code constants.

3  Failure posture ("cannot load ≠ silently adapt" for
   contract-grade records; violations fail loudly) —
   matches the no-silent-coercion and prohibited-
   construct enforcement of the canonical profile and
   the corpus's fail-closed posture (R-2 negative
   fixtures for Y-3 violations).

4  "Internal implementation records may be strongly
   typed" — consistent with Y-2: internal
   representation is free; the canonical serialisation
   surface is the contract.

5  Cross-language fixture consumability and the two-
   implementation invariant are operational readings of
   cross-implementation compatibility; they strengthen
   D-10's intent and contradict nothing.
```

## Refinement

```text
R-1  Generation-not-authoring. The fixture corpus must
     be GENERATED from ratified contract records
     (ADR-0140 D-2/D-3/D-10; RP-01 register discipline;
     R-N4 mitigation). The proposal's example directory
     (assertion-v1, relationship-v1, ...) is
     illustrative; hand-authored fixtures would create
     a second authority — the corpus's recorded
     anti-pattern. Recommended wording: the fixture
     corpus is a derived artefact with the same
     generation-only discipline as the Canonical
     Contract Register.
```

---

# P-08 — Interim Identity Posture

## Verdict

```text
CONSISTENT
```

## Consistency Evidence

```text
1  An interim provisioning posture is EXPLICITLY
   permitted by ADR-0142 (L1237–1239, per ECOS-F-08
   Area 8): the Tranche B identity dependency resolves
   either by the F10-OQ1 venue outcome or by a recorded
   interim posture. Recording this position exercises
   the permitted path.

2  "Identity required for attribution/governance/
   ownership/recording; not yet for federation/distributed
   trust/cross-mesh" — matches AR-1 attribution-as-
   references (PSU-004) and the ECOS-F-08 minimal-
   posture classification (P-08 minimal before
   implementation; full decision before Tranche B).

3  Deferred items correctly remain with their owners:
   identity issuance venue → F10-OQ1; identity/locator/
   discovery semantics → ED-30 (ACA-02.16 ownership
   confirmed; ACA-03.9 non-blocking). This position
   pre-empts neither.

4  "Locally issued, locally managed, authority
   controlled within the scope of an estate" — scoped
   to the estate, this creates no global authority and
   no issuance-authority determination; consistent with
   the position's own deferral list.

5  Invariant ("Tranche A requires stable attribution
   references; not global identity semantics") is the
   exact posture ECOS-F-08 Condition 3 requires.
```

## Effect When Recorded

```text
Completes gate G-04 (readiness assessment CD-3 partial
resolution for Tranche A; the F10-OQ1 venue decision
remains the Tranche B gate unchanged).
```

---

# Summary

| Position | Verdict | Gate effect when recorded |
|---|---|---|
| **P-01** Record Authoritative | Consistent with refinement (C-7 evaluation-path exclusion; F12-OQ2 disposition note) | Satisfies **G-01** |
| **P-05** Governance Representation | **CONFLICT** — retention invariant contradicts LC-3/LC-6, C-6, F:12.11, ADR-0136 default; lifecycle-act classification contradicts LC-1/LC-2. Reconciled formulation offered | Satisfies **G-02** only in reconciled form |
| **P-15** Serialisation Tooling | Consistent with refinement (generation-only fixtures) | Satisfies **G-03** |
| **P-08** Interim Identity Posture | Consistent | Satisfies **G-04** |

```text
If the Authority records P-01, P-15 and P-08 as proposed
(with refinements adopted or noted) and P-05 in the
reconciled form, all four pre-Tranche-A decision gates
(G-01..G-04) close. Remaining pre-opening items are then
only the recommended ones: G-09 (Copilot independent
challenge review of ECOS-F-08) and G-10 (ownership
recording act).
```

---

# Non-Authority Statement

```text
This assessment records no authority and creates no
doctrine. Verdicts are evidence-based consistency
findings against the ratified corpus, offered to the
Authority for its recording determination. The P-05
reconciled formulation is a proposal for the Authority
to adopt, amend or reject — its adoption would occur
through the Authority's own act, not through this
document. No register item is closed, no ownership is
assigned, no tranche is opened, no technology is
selected.
```
