# CAND-0128 Readiness Determination — Collection Model

**Candidate under determination:** CAND-0128 — Collection Model
(`.fugue/work/adr-candidates/CAND-0128-collection-model.md`)

**Quality review consumed:** `.fugue/work/adr-candidates/CAND-0128-collection-model-quality-review.md`
(49/50 PASS; DR-01 PASS; no Critical or Major findings; two Minor findings F-1 and F-2, both remediated during authoring; no outstanding remediation; Recommendation READY)

**Ratified baseline consumed:** ADR-0115, ADR-0116, ADR-0117, ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122, ADR-0123, ADR-0124

**Supporting inputs consumed:** ECOS-F-01 (candidate register, CAND-0128 entry), ECOS-F-02 (clustering), ECOS-F-03 (dependency graph), ECOS-F-04 (authoring backlog, Wave 6), ECOS-F-05 (understanding review)

**Determination date:** 2026-11-11
**Determination discipline:** readiness assessment only — no re-authoring, no new semantics, no deferred-question resolution, no technology selection, no quality re-review.

---

## Output 1 — Determination Summary

### Determination Category

```text
Category C — READY FOR RATIFICATION
```

### Overall Assessment

CAND-0128 is architecturally sound, boundary-clean against the full ratified baseline, quality-passed and dependency-ready. All determination questions D-01…D-12 are SATISFIED. The candidate may proceed to external disposition without conditions.

### Supporting Rationale

The candidate establishes Collections as a ratified organisation-artefact class with typed membership, single-parent acyclic hierarchy, a governance-profile configuration surface and an independent lifecycle, while preserving every ratified ownership and authority boundary it consumes. The ten commission outcomes are discharged one-to-one by Determinations 1–10; the routed decision F7-OQ6 is resolved without reopening governance identity, authority or acceptance semantics; and every source open question and future concern (F8-OQ1…OQ5, F8-FC1…FC7) carries an explicit class and owner.

---

## Output 2 — Determination Findings

### D-01 Collection Identity Sufficiency — SATISFIED

Determination 1 establishes Collection identity, purpose, ownership position, scope and architectural role at responsibility grade. **Collection = Scope And Purpose** is ratified with the artefact-class table (Assertions = Knowledge; Relationships = Meaning; Engrams = Understanding; Governance = Authority; Collections = Scope And Purpose). Collections are conclusively established as **organisation artefacts** and excluded from knowledge (ADR-0116 canonicality preserved), interpretation (Perspective ≠ Collection unchanged, ADR-0121), understanding (Engram boundaries unchanged, ADR-0122), governance (Authority Fabric unchanged, ADR-0124) and execution (Understanding Event boundaries unchanged, ADR-0123). Empty validity and creation-before-attribution are ratified. Suitable for downstream consumption.

### D-02 ADR Alignment — SATISFIED

The candidate consumes ADR-0115 (stewardship seams), ADR-0118 (independent relationship artefacts — membership never transfers ownership), ADR-0120 (storage represents, never defines — the structure is explicitly representation, not technology), ADR-0121 (Perspective ≠ Collection), ADR-0122 (Engram identity and acceptance state untouched by membership), ADR-0123 (Understanding Events are not collectable execution constructs) and ADR-0124 (Authority Fabric, instruments, axes, roles, policy classes, F7-OQ6 routing), and redefines none. Knowledge, relationship, vocabulary, interpretation, understanding and governance ownership; and storage authority — all remain with their ratified owners. The boundary preservation record (Determination 10) makes each invariant explicit.

### D-03 Membership Model Readiness — SATISFIED

Determination 2 completely establishes membership: typed (Artefact Type limited to Assertion | Relationship | Engram), reference-based (no duplication — One Assertion / Many Collections / No Duplication), many-to-many, independent (membership never mutates knowledge content, Fact Status, Engram Acceptance State or interpretation records), and evolutionary (recorded curation events with attribution; membership types Manual / Rule Derived / Query Derived / Imported; queries need not persist while references persist, F:8.13). The exclusions are architecturally justified, not asserted: Perspectives and Lenses are globally registered interpretation configuration (ADR-0121); Vocabulary entries are Registry-stewarded global artefacts (ADR-0119); Understanding Events are execution records whose outputs (Engrams) are the collectable products (ADR-0123). The exclusion set is complete — no candidate member class is left unaddressed.

### D-04 Boundary Integrity Readiness — SATISFIED

**Membership ≠ Ownership** and **Collection ≠ Authority** are ratified as boundary principles with operational content: a membership reference is authoritative *for membership* while the Fabric remains authoritative *for knowledge*; any governance-shaped effect of a collection is either configuration input to an instrument or authority expressly delegated through ADR-0124's Delegation instrument. Visibility participation is correctly bounded — the Visibility Policy is configuration consumed by the Visibility instrument; enforcement is fabric-side. Governance authority remains exclusively with ADR-0124. The Collection Owner role-name risk (R-5) is explicitly mitigated by the actor-held role reading.

### D-05 Stewardship Model Readiness — SATISFIED

Steward / Contributor / Consumer classes are defined with distinct responsibilities and explicit non-authority guarantees (contributors propose, never decide; consumers and subscribers gain no stewardship or authority, F:8.8). Stewardship responsibilities cover creation, maintenance, membership curation, review, supersession and retirement, and consume ADR-0124's independent Ownership/Stewardship/Visibility axes without conflict — the Collection Steward is the artefact-side record of a ratified governance role, never an inherent artefact power.

### D-06 Governance Participation Readiness — SATISFIED

**F7-OQ6 is resolved.** The Collection Governance Profile legitimately discharges the ADR-0124 routing: a responsibility-grade configuration surface consuming ADR-0124's ratified policy classes (governance policy class, admissibility inputs, review requirements, visibility defaults, audit tier, automation class). **One Governance Framework / Many Governance Profiles** is enforced by the explicit guarantees that the profile is configuration, never authority; the governance surface never fragments (F:7.11); acceptance semantics are untouched (membership ≠ acceptance — joining a collection never advances or substitutes any artefact's acceptance state); and mechanics ownership is preserved (precedence → CAND-0136; formal policy model → GOV programme; F7-OQ1/OQ4 discipline intact). ADR-0124 doctrine is fully preserved; the discharge reopens nothing.

### D-07 Collection Structure Readiness — SATISFIED

Determination 6 provides a complete responsibility-grade structure covering identity, purpose, scope, membership (rules and reference structure), governance state (profile), stewardship, lifecycle, lineage and metadata — explicitly representation, not storage technology. **F8-OQ1 is resolved** with a derived, not asserted, argument: defaults are attribution-time inputs applied once into the artefact's authoritative behaviour record (ADR-0117), therefore no persistent cross-collection default state exists to conflict; the ratified precedence Artefact Behaviour > Collection Defaults follows from the model. The resolution is architecturally complete.

### D-08 Lifecycle, Relationships and Hierarchies — SATISFIED

The five-state lifecycle (Draft/Active/Restricted/Archived/Retired) is complete with transition semantics, lifecycle independence (archiving/retirement never affects members) and governance-informed restricted states. Split, merge and supersession operate on membership references with lineage (Merged From / Split From / Supersedes / Derived From) and retained membership history; retirement releases live references, never history. **F8-OQ4 is resolved** as to mechanism and authority: collections participate as first-class Synaptic relationship participants; predicate meaning remains Registry-owned under ADR-0119; containment is a hierarchy reference, never a relationship. **F8-OQ5 is resolved**: one parent / many children, acyclic, with aggregation semantics; the multi-parent alternative is explicitly deferred with a reopen condition rather than silently dropped.

### D-09 Discovery and Consumption Readiness — SATISFIED

Determination 9 defines collection participation in discovery (pre-understanding filter; optional accelerators, never mandatory boundaries; Registry-concern discoverability), subscription (interest registration, visibility-constrained, authority-free) and filtering (Governance Filter → Collection Filter → Discovery ordering; multi-collection visibility union/intersection semantics explicitly routed to the ADR-0124 Visibility instrument and CAND-0130). Collections participate in discovery and do not own discovery behaviour. Consumption contracts exist for CAND-0130, CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144 and the optional-track CAND-0116, each naming what is consumed and what remains with the consumer.

### D-10 Open Question Disposition — SATISFIED

All recorded questions and concerns carry explicit class and owner (Determination 10):

```text
F8-OQ1  Resolved        Determination 6  (default resolution)
F8-OQ2  Routed          CAND-0130        (recommendation/ranking)
F8-OQ3  Partially resolved + Deferred
                        interest ratified here; eventing → optional
                        Eventing ADR; delivery mechanics → CAND-0144
F8-OQ4  Resolved        Determination 8  (participation + authority;
                        entry set via the ratified Registry process)
F8-OQ5  Resolved        Determination 8  (one parent/many children;
                        DAG alternative deferred with reopen condition)
F8-FC1  Deferred        distributed-fabric/exchange foundations
F8-FC2  Routed          CAND-0130
F8-FC3  Deferred        operations wave (provider model)
F8-FC4  Deferred        pending CAND-0130 goals + GOV policy mechanics
F8-FC5  Routed          CAND-0130 / ADR-0124 interplay
F8-FC6  Deferred        unowned, explicitly recorded as such
F8-FC7  Deferred        CAND-0139/CAND-0140 (federation)
F7-OQ6  Resolved        Determination 5  (routing from ADR-0124 discharged)
```

**No silent resolution, no unowned question, no boundary leakage.** The remediated visibility-semantics gap (quality-review finding F-2) is verified: multi-collection visibility semantics are explicitly routed to the ADR-0124 Visibility instrument and CAND-0130 in Determination 9 and Follow-On Consideration F-1 — the gap is closed as a recorded routing, not a silent omission.

### D-11 Dependency Readiness — SATISFIED

The following may author against CAND-0128 without reopening Collection semantics. Rationale per consumer:

```text
CAND-0130  Discovery Model
           consumes the ratified ordering (Governance Filter →
           Collection Filter → Discovery), optional-accelerator
           status, Registry-concern discoverability, multi-collection
           visibility routing, and receives F8-OQ2/F8-FC2. Nothing
           about collection identity, membership or governance is
           open to it.

CAND-0132  (commission label: Subscription Model; register title:
           Discovery Ranking Strategy Model)
           either reading consumes ratified surfaces only —
           ranking-eligible collection metadata (Name/Description/
           Purpose/Scope) or the ratified subscription-as-interest
           boundary; no collection semantics reopen. The title
           discrepancy is recorded here for the authority; it does
           not affect readiness.

CAND-0137  Mesh Re-Evaluation and Contradiction
           consumes the ratified rule that membership follows
           artefact outcomes only through recorded curation acts —
           re-evaluation never auto-mutates membership. This is a
           stable contract, not an open question.

CAND-0139  (commission label: Visibility Model; register title:
           Knowledge Exchange Modes and Agreements)
           either reading is served: the Visibility-instrument
           consumption of collection visibility configuration is
           bounded (configuration, never enforcement), and the
           exchange reading consumes collection identity, scope and
           lineage as the exchange unit with federation deferred
           (F8-FC7). The title discrepancy is recorded for the
           authority; it does not affect readiness.

CAND-0143  Persistence and Recovery
           consumes the persistence contract: collection records and
           membership references persist; recovery restores identity,
           membership, lineage and configuration. Storage-neutral.

CAND-0144  Operational Durability
           consumes visibility-enforcement availability expectations
           and receives the operational half of F8-OQ3 (event
           delivery). Well-bounded.
```

CAND-0128 may now serve as the authoritative Collection Model record.

### D-12 Architectural Completeness — SATISFIED

A future architect can answer all seven questions from this ADR plus the ratified baseline alone:

```text
What is a Collection?                     Determination 1
What can be collected?                    Determination 2
Who owns membership?                      Determinations 2 and 4
How does collection governance work?      Determination 5
How do collections participate in
relationships?                            Determination 8
How do collections participate in
discovery?                                Determination 9
How do collection hierarchies behave?     Determination 8
```

DR-01 (quality review) conclusions remain valid under readiness review: every determination traces through named source locators and ratified boundaries with reasoning chains present in the text; no oral knowledge is required.

---

## Output 2 — Findings Review

```text
Critical    none
Major       none
Minor       F-1 (citation drift), F-2 (visibility-semantics gap)
            — both remediated during authoring per the quality
            review; verified during this determination (D-10);
            neither remains readiness-impacting
Observations  O-1 (Addendum A working data model superseded by
            Determination 6 — recorded in Follow-On F-8); O-2
            (register title vs commission label discrepancy for
            CAND-0132 and CAND-0139 — recorded in D-11 for the
            authority, non-blocking)
```

No findings remain readiness-impacting.

## Output 3 — Dependency Assessment

CAND-0128 may serve as the authoritative Collection Model record. The organisation layer is now defined at responsibility grade with stable consumption contracts for the discovery, distributed-fabric, exchange, persistence and durability waves; successor ADRs can author against it without reopening collection identity, membership, hierarchy, governance-profile or boundary semantics.

## Output 4 — Disposition Recommendation

```text
Recommend Ratification
```

Justification: architecture sound (D-01, D-04, D-06, D-07, D-08); ratified baseline fully consumed and preserved (D-02); quality passed 49/50 with DR-01 PASS and no outstanding remediation; all open questions dispositioned with owners (D-10); dependency contracts ready (D-09, D-11); architecturally complete (D-12). No conditions remain.

## Output 5 — Promotion Readiness

Suitable for promotion as:

```text
ADR-0125
Collection Model
```

Verified under the ratification-order numbering policy:

```text
ADR-0124  already assigned (Governance Stewardship Model)
ADR-0125  next free identifier (verified against docs/adr/)
```

Promotion-time editorial applications required (to be executed under the authority disposition commission):

```text
E-1  Create docs/adr/ADR-0125-collection-model.md with the ratified
     corpus header: Status line, Depends On ADR-0115…ADR-0124,
     Blocks line (authorising CAND-0130, CAND-0132, CAND-0137,
     CAND-0139, CAND-0143, CAND-0144, CAND-0116 and future
     organisation-layer ADRs), Source Candidate line, Ratification
     line, Numbering line — following the ADR-0122 → ADR-0124
     promotion pattern.
E-2  Evidence Basis section (by reference): the authority
     disposition, the quality-review sidecar, this readiness
     determination, the ratified baseline ADR-0115…ADR-0124, the
     ECOS-F extraction package, the authoring commission, and the
     F:8 primary source.
E-3  Numbering Note: CAND-0128 → ADR-0125 under ratification-order
     numbering (candidate/corpus offset accepted and intentional).
E-4  Ratified Status section with the boundary paragraph (refines/
     consumes ADR-0115…ADR-0124; successor non-redefinition list;
     F7-OQ6, F8-OQ1, F8-OQ4, F8-OQ5 resolved; F8-OQ2, F8-OQ3,
     F8-FC1…FC7 routed/deferred with owners).
E-5  Update the candidate to Dispositioned status with Disposition
     Authority and Disposition line.
E-6  Update docs/adr/README.md index and the numbering-offset note
     (CAND-0128 → ADR-0125).
```

## Output 6 — Successor Guidance

### For CAND-0130 (Discovery Model)

```text
Collection membership consumption   the collection filter stage
                                    consumes membership references
                                    plus visibility policy; membership
                                    is authoritative for membership,
                                    never for knowledge

Hierarchy consumption               single-parent aggregation is
                                    ratified; discovery may aggregate
                                    parent queries from children but
                                    may not redefine hierarchy rules

Governance profile consumption      profiles bound what is
                                    discoverable per collection;
                                    precedence and formal schemas
                                    remain with CAND-0136/GOV

Visibility boundary consumption     multi-collection visibility
                                    union/intersection semantics are
                                    owned here (routed, Determination 9)

Discovery participation rules       collections are optional
                                    accelerators, never mandatory
                                    boundaries; discovery must operate
                                    directly against the Fabric;
                                    receives F8-OQ2/F8-FC2

Subscription participation rules    subscription is interest
                                    registration only; eventing model
                                    owned by the optional Eventing ADR

Authority preservation              discovery owns no membership,
                                    governance or hierarchy authority
```

### For CAND-0139 (Visibility Model, per commission label)

```text
Visibility boundary consumption     collection Visibility Policies are
                                    configuration inputs; the
                                    Visibility instrument (ADR-0124)
                                    owns enforcement and the
                                    multi-collection semantics routed
                                    from Determination 9

Membership visibility               visibility operates as a
                                    pre-understanding filter before
                                    discovery and traversal; non-visible
                                    collections are boundaries within
                                    that filter

Authority preservation              collections express visibility
                                    configuration; they never enforce it
```

### Future Organisation-Layer ADRs

```text
Permitted extensions                new membership types, profile
                                    parameter refinements, hierarchy
                                    tooling — as implementation of the
                                    ratified model, never as new
                                    authority or ownership

Required consumption rules          all collection acts route through
                                    the ratified membership types,
                                    hierarchy rules and governance
                                    profile surface; stewardship
                                    follows Determination 4

Boundary preservation constraints   Membership ≠ Ownership,
                                    Collection ≠ Authority,
                                    containment-is-not-a-relationship,
                                    Perspective ≠ Collection, and the
                                    member-class exclusions are
                                    immutable without a foundation
                                    amendment

Foundation-amendment requirements   any change to collection identity,
                                    membership classes, hierarchy
                                    constraints or governance-profile
                                    authority boundaries requires a new
                                    ADR explicitly amending ADR-0125 —
                                    silent divergence is prohibited

Deferred question handling          F8-OQ2/F8-FC2 (→ CAND-0130),
                                    F8-OQ3 eventing (→ optional
                                    Eventing ADR / CAND-0144), F8-FC1/
                                    FC7 federation (→ exchange
                                    foundations), F8-FC3 providers (→
                                    operations wave), F8-FC4 dynamic
                                    membership (→ pending CAND-0130 +
                                    GOV), F8-FC5 (→ CAND-0130/ADR-0124),
                                    F8-FC6 analytics (unowned — must be
                                    explicitly claimed), F8-OQ5 DAG
                                    remainder (reopen only via a future
                                    organisational-architecture ADR upon
                                    ratified demand)
```

---

## Determination Record

```text
CAND-0128 Readiness Determination
Category:      C — Ready For Ratification
Findings:      D-01…D-12 all SATISFIED
Quality:       49/50 PASS, DR-01 PASS, no outstanding remediation
Recommendation: Recommend Ratification
Promotion target: ADR-0125 Collection Model
Date:          2026-11-11
Discipline:    readiness assessment only — authoring, quality review
               and authority disposition remain external
```
