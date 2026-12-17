# AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PERSISTENT-PREDICATE-READY-SYMBOL-TABLE-AND-RESOLUTION-DESIGN-ADDENDUM-01

WS6-C Scoped Design Addendum: Multi-Object Alias Resolution, Predicate-Ready Discovery, Persistent Binding Evidence, Replay and Future Mesh Recovery

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-C
Classification: Binding architectural design amendment and evidence-only design commission
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Controlling design commission

AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01

Supporting evidence
WS6C0-ARCHITECTURAL-ASSESSMENT-EVIDENCE-01.md, including Addendum 01.
WS6C-DESIGN-READINESS-EVIDENCE-01.md.

Preservation baseline

XM8 SHA-256:

7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081

Membership: 399, LOCKED.

1. Purpose

The Authority amends the preferred WS6-C Effective IR member-registry design.

The previous design direction assumed that an authored alias would resolve to one canonical persona or member instance.

That assumption is insufficient for the intended long-term Chorais architecture.

A future using declaration may need to identify:

One persona.
Several eligible personas.
A cluster.
An assembly.
A provider or execution resource.
A dynamically discovered set of compatible registry objects.
Other registered object types introduced by future language revisions.

The Authority therefore directs that the preferred registry design be generalised into a:

Persistent, Predicate-Ready Resolution Symbol Table (PPRST).

The name is provisional.

The design SHALL support:

One authored symbol mapping to zero, one or multiple candidate registry objects.
Explicit registry resolver identity.
A reserved predicate/filter specification.
Deterministic candidate selection.
Stable logical member identity.
Separately attributable physical execution binding.
Persisted resolution evidence.
Historical replay without rediscovery.
Future governed re-resolution.
Future partial-failure recovery and rebinding.
Registry object-type extensibility.
Compatibility with existing WS-3 interpolation.

This addendum commissions design only.

2. Binding Architectural Determination

The Authority adopts the following principle:

An authored alias is a stable symbolic reference to a resolution contract, not necessarily a permanent one-to-one reference to a registry object.

The resolution contract may identify a candidate set, apply future predicates, select an eligible binding and preserve the evidence required to reconstruct that selection.

A selected logical member remains stable for the accepted execution epoch.

Historical replay uses recorded bindings and journal evidence.

Future recovery may repeat discovery and selection under a separately authorised governance contract, producing a new attributable binding event.

This supersedes the earlier assumption that every symbol-table entry must contain exactly one canonical persona reference.

It does not supersede the requirement that a scalar member reference resolve unambiguously.

3. Three Distinct Resolution Concepts

Zed SHALL design these as separate concepts.

3.1 Symbol

The authored reference.

For example:

Rev


The symbol identifies a resolution contract.

It is not inherently a persona ID.

3.2 Candidate set

The zero, one or multiple registry objects matching that contract.

For example:

Rev → [Reviewer@1.0.0, Reviewer@1.1.0, Reviewer@2.0.0]


This is illustrative only.

A candidate set does not automatically confer execution eligibility.

3.3 Selected binding

The specific object or member instance selected for an execution.

For example:

Rev → Reviewer@1.1.0


The selected binding SHALL be recorded independently of the candidate set.

Cardinality rule

A symbol may have multiple candidates.

However, a reference requiring one member SHALL have exactly one authorised selected binding before dispatch.

Zero eligible candidates SHALL fail explicitly.

Multiple eligible candidates without an authorised selection rule SHALL fail explicitly.

No arbitrary first-match selection is permitted.

4. Proposed Symbol-Table Schema

The Authority directs Zed to assess the following conceptual representation.

It is not an approved Effective IR serialisation format.

resolution_symbol_table:
  schema_version: 1

  symbols:
    Deliberate.Rev:
      symbol:
        name: Rev
        scope: Deliberate
        kind: member

      resolution_contract:
        resolver:
          name: persona_registry
          version: 1

        target:
          object_types:
            - persona

        query:
          canonical_name: Reviewer

        predicates:
          schema_version: 1
          expression: null
          status: reserved

        cardinality:
          candidates: multiple
          selected: exactly_one

        selection:
          policy: deterministic
          policy_version: 1

      candidates:
        - registry_object_id: persona:Reviewer@1.0.0
        - registry_object_id: persona:Reviewer@1.1.0

      binding:
        logical_member_id: member:7f3a
        selected_registry_object_id: persona:Reviewer@1.1.0
        execution_binding_id: null

      evidence:
        resolution_event_id: resolution:913
        candidate_set_digest: "<sha256>"
        selection_digest: "<sha256>"

      recovery:
        rediscovery_permitted: false
        recovery_policy: null

Schema interpretation

The proposed schema separates:

Authored symbol identity.
Resolution query.
Resolver implementation identity.
Future predicates.
Candidate-set evidence.
Selection policy.
Selected logical binding.
Physical execution binding.
Replay evidence.
Recovery permissions.

Zed SHALL assess whether these belong in one Effective IR structure or in an Effective IR declaration with separate persisted runtime resolution records.

The preferred outcome is a compact immutable Effective IR resolution contract with append-only execution-specific resolution evidence.

5. Predicate-Ready Resolution
5.1 Future language capability

The Authority anticipates future authored declarations containing filtering predicates.

Illustrative future syntax might resemble:

using {
    persona where capability == "review"
        and version >= "1.0.0"
        as Rev
}


This syntax is conceptual and is not authorised for implementation.

The existing Chord grammar does not currently support such member-selection predicates.

5.2 Mandatory reserved field

The symbol-table design SHALL include a predicate specification capable of future extension.

At minimum:

predicates:
  schema_version: 1
  expression: null
  status: reserved


Zed SHALL determine:

How predicates will be represented.
How their schema will be versioned.
How resolver compatibility will be declared.
How unsupported predicates fail explicitly.
How predicate evaluation evidence will be preserved.
How object-type-specific predicates will be constrained.
How future predicates can be added without redefining symbol identity.

Current WS6-C rule

Predicate syntax and evaluation remain out of implementation scope.

A non-empty unsupported predicate SHALL NOT be silently ignored.

6. Resolver and Object-Type Extensibility

The Authority directs that the resolution contract must not be hard-coded to persona registries.

The design SHALL accommodate future resolver classes such as:

Resolver class	Potential target
Persona registry	Persona definitions
Cluster registry	Cluster definitions
Assembly registry	Assemblies
Execution-resource registry	Eligible executors
Provider registry	Provider capabilities
Future registered resolver	Other supported objects

These are architectural extension points, not assertions that corresponding registries currently exist.

Required resolver contract

Each resolver SHALL eventually expose:

Resolver name.
Resolver version.
Supported object types.
Query schema.
Predicate compatibility.
Candidate identity.
Deterministic ordering contract.
Selection-policy compatibility.
Error classification.
Provenance and integrity evidence.

No generic registry-discovery engine is authorised for WS6-C implementation.

7. Stable Logical Identity
7.1 Identity separation

The design SHALL distinguish:

Authored symbol identity

Deliberate.Rev


Logical member identity

member:<stable-id>


Selected registry-object identity

persona:Reviewer@1.1.0


Physical execution identity

executor:<binding-id>


These SHALL NOT be treated as interchangeable.

7.2 Stability contract

The Authority prefers a logical member ID derived deterministically from:

Stable authored programme scope.
Stage identity.
Symbol identity.

The logical member ID SHALL NOT depend on:

Candidate ordering.
Selected registry object.
Physical executor.
Network address.
Provider availability.

Consequence

The selected registry object may change under a future authorised recovery event without changing the logical member identity.

However, changing the authored alias or containing stage may legitimately change the logical member ID.

Zed SHALL determine the exact derivation and collision rules.

8. Candidate-Set and Selection Evidence

Every completed resolution event SHALL be designed to preserve:

Resolution event identity.
Resolver name and version.
Original query.
Predicate specification and version.
Registry snapshot or equivalent consistency reference, where available.
Candidate registry-object identities.
Candidate ordering.
Eligibility and rejection reasons.
Selection policy and version.
Selected registry-object identity.
Logical member identity.
Physical binding identity, if applicable.
Governance admission evidence.
Resolution integrity digest.
Applicable execution epoch.

Determinism requirement

Given the same recorded candidate set, predicates and selection policy, the selection result SHALL be reproducible.

A fresh search against a changed registry is a new resolution event, not a replay of the old event.

9. Historical EMR Replay

Historical replay SHALL remain independent of current registry availability.

It SHALL use:

Recorded logical member identity.
Recorded selected registry-object identity.
Recorded output index.
Accepted typed output.
Recorded resolution evidence.
Recorded integrity information.

Mandatory rule

Historical replay SHALL NOT rerun registry discovery, reevaluate live predicates or substitute a different selected object to reconstruct an accepted historical outcome.

If required historical evidence is unavailable or invalid, replay SHALL fail explicitly.

The current EMR integrity contract remains binding.

10. Future Recovery, Restart and Rebinding

The Authority recognises that persistent resolution specifications could support recovery when:

A selected executor becomes unavailable.
Network connectivity is interrupted.
An assembly is halted.
An execution is frozen.
A previously selected resource is no longer eligible.
A mesh participant disappears.

The symbol-table design SHALL preserve the information necessary for future governed recovery.

Proposed recovery sequence

The future recovery contract may:

Recover the persisted logical symbol and resolution contract.
Determine whether recovery is authorised.
Revalidate governance.
Re-execute the recorded resolver query.
Apply the applicable predicate specification.
Construct a new eligible candidate set.
Apply the authorised selection policy.
Establish a new physical binding.
Record a new resolution event.
Preserve the previous binding and its history.
Resume or retry only under explicit execution-safety rules.

Critical distinction

Rebinding does not automatically authorise re-execution.

The recovery contract must eventually address:

Duplicate execution.
Idempotency.
Partial output acceptance.
Conflicting results.
Execution fencing.
Network partitions.
Resource ceilings.
Governance changes.
Retry limits.

These remain outside WS6-C behavioural implementation.

11. WS6-C and WS6-D Allocation
WS6-C: Resolution Foundation

WS6-C SHALL design:

Persistent symbol-table schema.
Multi-candidate resolution representation.
Resolver identity and query specification.
Reserved predicate fields.
Stable logical member IDs.
Alias-authoritative WS-3 references.
Alias-indexed multiple outputs.
Resolution provenance.
Historical EMR replay.
Future recovery interface.

WS6-C implementation scope remains subject to a separate Authority commission.

WS6-C boundary

WS6-C SHALL NOT implement:

Dynamic predicate evaluation.
Generic cross-registry discovery.
Live mesh rebinding.
Network-partition recovery.
Automatic replacement execution.
Institutional Arbiter authority.
Chairman semantics.

WS6-D: Advanced Collective Intelligence

WS6-D SHALL consume the WS6-C identity and resolution contracts.

Its design MAY include:

Governed rediscovery.
Dynamic candidate selection.
Execution rebinding.
Recovery provenance.
Institutional roles.
Multi-round deliberation.
Advanced consensus.
Arbiter and Chairman authority.

These remain subject to WS6-D scope and certified-surface approval.

Further boundary

General mesh infrastructure may require a separate workstream or commission beyond WS6-D.

This addendum does not automatically assign every distributed execution requirement to WS6-D.

12. WS-3 Binding Invariants

The authored reference remains:

${stages.Deliberate.members.Rev.outputs.0.statement}


The runtime may use internal logical and selected-object identities, but these SHALL NOT leak into the authored reference.

The design SHALL preserve:

Exact alias-key lookup.
No silent canonical-name fallback.
Zero-based output indexing.
Typed field access.
Stable member-instance attribution.
Explicit unresolved-symbol failure.
Explicit invalid-output-index failure.
Existing single-output compatibility.
One authoritative WS-3 binding resolver.
No second interpolation language.

A multi-candidate symbol SHALL NOT be exposed as a scalar member value until a valid selected binding exists.

13. EMR Identity and Integrity Requirements

Zed SHALL reconcile the proposed symbol-table contract with the existing EMR identity model.

The design SHALL distinguish:

Stable identity
Programme or assembly scope.
Stage identity.
Authored symbol.
Logical member ID.

Resolution-event identity
Resolver.
Query.
Predicate specification.
Candidate-set digest.
Selection policy.
Selected registry object.
Resolution event ID.

Output identity
Logical member ID.
Output index.
Schema identity.
Accepted value digest.

Execution identity
Execution ID.
Physical binding ID.
Execution epoch.

The design SHALL determine which dimensions participate in journal identity tuples and which remain provenance fields.

Do not expand the EMR identity tuple indiscriminately.

The accepted journal conflict, integrity and replay guarantees SHALL remain intact.

14. Additional Design Acceptance Gates

The original DES-C01..DES-C20 remain binding.

The following are added.

Gate	Requirement
DES-C21	Persistent symbol-table schema specified
DES-C22	Multi-candidate symbol resolution represented
DES-C23	Resolver identity and version specified
DES-C24	Predicate-ready field and compatibility contract specified
DES-C25	Stable logical member-ID strategy specified
DES-C26	Candidate-set and selection evidence specified
DES-C27	Historical replay independent of rediscovery
DES-C28	Resolution-event integrity and versioning specified
DES-C29	Logical versus physical binding distinguished
DES-C30	Future governed re-resolution interface specified
DES-C31	Partial-failure and duplicate-execution risks identified
DES-C32	WS6-D and mesh successor boundaries preserved

DES-C01..DES-C32 SHALL be individually evidenced.

15. Additional Required Design Deliverables

The original WS6C-DES-D01..D16 remain required.

The following addenda are mandatory:

WS6C-DES-D17: Persistent Resolution Symbol-Table Schema.

WS6C-DES-D18: Multi-Object Resolver and Candidate-Set Contract.

WS6C-DES-D19: Predicate-Ready Query and Compatibility Contract.

WS6C-DES-D20: Stable Logical Identity and Binding Model.

WS6C-DES-D21: Resolution Event, Selection and Provenance Evidence.

WS6C-DES-D22: Historical Replay and Future Recovery Separation.

WS6C-DES-D23: WS6-D and Mesh Recovery Interface Handover.

WS6C-DES-D24: Revised Certified-Surface and Implementation-Readiness Assessment.

16. Mandatory Design Questions

Zed SHALL explicitly determine:

Can Effective IR represent one symbol with multiple candidate objects without breaking accepted IR contracts?
Should the symbol table live directly in Effective IR or be referenced through an immutable resolution-contract object?
Can the current uses-block resolution mechanism be extended without conflating lookup aliases and member-instance aliases?
How should a candidate set be represented and ordered?
How should resolver versions be recorded?
How should future predicates be serialised and versioned?
What happens when a predicate is unsupported?
What happens when candidate selection is ambiguous?
Can the same logical member retain identity across replacement physical bindings?
What constitutes a new logical member rather than a replacement execution?
Can historical replay remain fully independent of live registry state?
How should candidate-set and selection evidence be journalled?
Which identity dimensions belong in EMR keys?
How can existing accepted-output records remain compatible?
Does this design introduce a new registry subsystem or merely extend Effective IR?
What minimum schema can WS6-C implement without prematurely building mesh infrastructure?
Which future recovery operations require new governance and standing-pause authority?
Can WS6-D introduce institutional roles without changing the symbol identity contract?

17. Certified-Surface and Preservation Direction

Zed SHALL reassess the WS6C-DR S1–S14 schedule against this expanded design.

Particular attention SHALL be given to:

Effective IR representation.
Alias and symbol resolution.
Registry query and predicate carriage.
Runtime member identity.
WS-3 binding.
Collective provenance.
EMR journal identity.
Replay selection.
Future execution-binding interfaces.

The assessment SHALL identify:

Existing surfaces sufficient for the design.
Additional surfaces required.
XM8-pinned surfaces.
Frozen-contract implications.
Proposed narrow exceptions.
Compatibility and migration obligations.
Any new concern requiring Authority adjudication.

No certified-surface modification is authorised.

18. Execution Direction

Zed SHALL complete the addendum within the existing bounded WS6-C scoped design cycle, or as a separate evidence-only continuation if that cycle has already been recorded.

Authorised
Read-only source inspection.
Schema design.
Resolution-contract modelling.
Static compatibility assessment.
Proposed tests and fixtures.
Additive evidence.
Additive governance recording.

Not authorised
Grammar or parser modification.
Runtime implementation.
Registry-discovery implementation.
Predicate evaluation.
Mesh recovery.
EMR schema modification.
Consensus-engine wiring.
XM8 manifest modification.
Remote push.
New .fugue/work/ population.

19. Recording and Authority Return

Zed SHALL:

Record this addendum verbatim.
Preserve the original scoped design commission.
Identify superseded single-target assumptions.
Incorporate the multi-candidate symbol-table design.
Preserve the WS6-C/D scope separation.
Complete DES-C21..DES-C32.
Produce WS6C-DES-D17..D24.
Reconcile the original DES-C01..DES-C20.
Update the certified-surface assessment.
Append the design milestone to the session log.
Update Working State additively.
Preserve the XM8 baseline.
Return one consolidated implementation-readiness recommendation.

No historical evidence may be retrospectively rewritten.

20. Final Authority Determination

D-1: The Effective IR member registry is EXPANDED INTO A PERSISTENT, PREDICATE-READY RESOLUTION SYMBOL-TABLE DESIGN.

D-2: A symbol SHALL support ZERO, ONE OR MULTIPLE REGISTRY CANDIDATES.

D-3: Resolver name, version, query and future predicate specification SHALL be represented.

D-4: Candidate-set and selected-binding evidence SHALL remain distinct.

D-5: Logical member identity SHALL remain independent of physical execution binding.

D-6: Historical EMR replay SHALL NOT require rediscovery.

D-7: Future recovery MAY repeat discovery only under separately authorised governance.

D-8: WS6-C SHALL retain alias-authoritative, indexed WS-3 references.

D-9: WS6-C remains CHAIRMAN-FREE AND NON-PRIVILEGED.

D-10: Arbiter and institutional adjudication remain WS6-D SCOPED.

D-11: DES-C01..DES-C32 and WS6C-DES-D01..D24 are MANDATORY.

D-12: O-R10 and all thirteen standing pauses remain BINDING.

D-13: XM8 remains LOCKED AT 399 MEMBERS.

D-14: Behavioural implementation remains NOT AUTHORISED.

D-15: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AMEND WS6-C SCOPED DESIGN TO REQUIRE PERSISTENT, MULTI-CANDIDATE, PREDICATE-READY SYMBOL RESOLUTION

Symbol identity: Authored alias
Resolution: Multi-candidate, explicit selection
Predicates: Reserved and versioned; execution deferred
Internal identity: Stable logical member ID
Execution binding: Separately attributable
EMR: Historical replay independent of rediscovery
Recovery: Future governed rediscovery and rebinding
WS6-C: Collective agreement, no Chairman
WS6-D: Institutional Arbiter and advanced adjudication
Consensus: Unwired
XM8: 399-member locked baseline
Behavioural implementation: Not authorised
Remote push: Not authorised

End of Authority Design Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PERSISTENT-PREDICATE-READY-SYMBOL-TABLE-AND-RESOLUTION-DESIGN-ADDENDUM-01

---

Filing note: recorded verbatim by the Executor (Zed) within the bounded read-only FM-M7 design cycle, 2026-12-17. Repository HEAD at recording: 6217047b1753cb224bf1e887cace9e41903f4dbe (unchanged, no commits). XM8 manifest independently recomputed at recording: 7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081, membership 399, locked, X.M.8 — exact match. Recording is additive; no historical record rewritten; no remote push.
