# AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01

WS6-C Governed Collective Agreement: Scoped Architecture, Effective IR Alias Registry, Stable Member Identity, Multiple-Output Binding, Provenance and Replay

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-C, Governed Collective Agreement
Classification: Scoped architectural design and implementation-readiness commission
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-TWO-PHASE-SCOPE-RATIFICATION-AND-ARBITER-ASSESSMENT-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-SCOPE-ALIGNMENT-ALIAS-BINDING-AND-WS6C-DESIGN-READINESS-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6B-FINAL-CLOSURE-AND-WS6C-PROGRESSION-01
Authoritative evidence
WS6C0-ARCHITECTURAL-ASSESSMENT-EVIDENCE-01.md, including Addendum 01.
WS6C-DESIGN-READINESS-EVIDENCE-01.md.
Accepted preservation baseline

Manifest: tests/fixtures/mvp/lockdown_manifest.json
SHA-256: 7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081
Membership: 399
Status: X.M.8 LOCKED

1. Purpose

The Authority commissions the detailed architectural design of WS6-C.

The design SHALL establish how authored member aliases become stable, executable and replayable identities through Effective IR, without exposing internal IDs through WS-3 interpolation.

The commission SHALL also reconcile the complete WS6-C scope:

Governed collective agreement.
Authored member aliasing.
Effective IR member-identity registry.
Stable member-instance identity.
R-28 multiple-output materialisation.
Alias-indexed WS-3 binding.
Collective provenance and execution trace.
Collective EMR journalling and replay.
R-29/R-30 provider/model attribution.
Certified-surface and preservation requirements.
Deterministic and live acceptance criteria.
WS6-D successor compatibility.

No behavioural implementation, grammar modification, manifest re-freeze or consensus-engine wiring is authorised.

2. Binding Architectural Principles

The following principles govern the design.

P1. Authored aliases are authoritative references

An explicitly authored member alias SHALL be the public reference identity for that member.

P2. Effective IR resolves identity

Effective IR SHALL establish the authoritative relationship between:

Authored alias.
Member-instance identity.
Canonical persona identity.
Containing stage identity.

P3. Internal IDs remain internal

WS-3 interpolation SHALL NOT require authors to know or supply internal member IDs.

P4. One binding resolver

The existing WS-3 reference resolver SHALL remain authoritative.

No second binding resolver or independent identity lookup engine may be introduced.

P5. Canonical identity remains attributable

An alias SHALL NOT replace or erase the canonical persona name and version.

P6. Replay is evidence-based

Replay SHALL reconstruct the accepted recorded outcome without reinvoking the provider.

It SHALL NOT claim that a new model invocation would reproduce the same output.

P7. No privileged decision-maker

WS6-C SHALL remain Chairman-free and Arbiter-agnostic.

Institutional Arbiter and Chairman semantics belong to WS6-D.

P8. Preserve accepted execution

Existing WS6-A/B behaviour SHALL remain compatible wherever no new authored alias or decision procedure is used.

Any unavoidable compatibility change must be identified for Authority adjudication.

3. Effective IR Member-Identity Registry
3.1 Preferred architecture

The Authority adopts an Effective IR member-identity registry as the preferred design, subject to Zed's feasibility and certified-surface assessment.

The registry SHALL be a resolved identity table, not a new runtime subsystem.

It SHALL provide a single authoritative mapping from authored member references to executable member instances.

Proposed schema

The following is a conceptual schema, not an approved serialisation format:

member_registry:
  schema_version: 1

  stages:
    Deliberate:
      members:
        Rev:
          member_id: "member:<stable-id>"
          authored_alias: "Rev"
          canonical_persona:
            name: "Reviewer"
            version: "1.0.0"
          stage_identity: "Deliberate"
          source_order: 0
          reference_key: "Rev"
          identity_origin: "authored_alias"


Zed SHALL determine the appropriate Effective IR representation and whether an existing structure can be extended rather than introducing a parallel schema.

3.2 Mandatory registry fields
Field	Purpose
schema_version	Version the registry contract
stage_identity	Identify the containing stage
member_id	Stable internal member-instance identity
authored_alias	Preserve the author's declared alias
canonical_persona.name	Preserve canonical persona name
canonical_persona.version	Preserve canonical persona version
reference_key	Authoritative WS-3 member key
source_order	Preserve authored ordering
identity_origin	Distinguish explicit alias from legacy identity
output_identity	Define association with individually indexed outputs

The precise location of output_identity may be in the output record rather than the registry entry. Zed SHALL assess this distinction.

3.3 Registry invariants

The design SHALL ensure:

One member instance has exactly one stable internal identity.
One stage-scoped alias resolves to exactly one member instance.
Different aliases may reference the same canonical persona definition.
Different member instances SHALL NOT collapse into one identity.
Duplicate aliases within a stage fail explicitly.
Canonical persona identity remains separate.
Unknown aliases fail explicitly.
No silent canonical-name fallback bypasses an alias.
The registry is immutable for the duration of an execution.
Registry identity remains attributable through provenance and replay.

4. Stable Member-ID Strategy
4.1 Authority direction

The Authority prefers deterministic member-instance IDs derived from resolved authored identity.

Random identifiers and positional indices SHALL NOT be adopted as the default persistent identity strategy without specific justification.

Zed SHALL compare at least three approaches.

Strategy A: Stage and alias-derived identity

Conceptually:

member_id = stable_hash(
    programme_scope,
    stage_identity,
    authored_alias
)


Advantages:

Deterministic.
Independent of member ordering.
Straightforward registry reconstruction.
Naturally stage-scoped.

Limitation:

Renaming the stage or alias changes the derived identity.

Strategy B: Canonical declaration-derived identity

Conceptually:

member_id = stable_hash(
    resolved_declaration_identity,
    canonical_persona_identity,
    member_instance_discriminator
)


Advantages:

Can preserve identity independently of alias spelling.
Separates identity from presentation.

Limitations:

Requires a stable declaration discriminator.
Risks complexity when declarations are reordered or duplicated.

Strategy C: Persisted member-instance identity

An identity is assigned once and retained in the effective representation or an authoritative identity record.

Advantages:

Potentially stable across alias and stage renaming.
Supports long-lived identity.

Limitations:

Requires lifecycle management.
Introduces additional persistence and migration obligations.
May exceed MVP needs.

4.2 Preferred strategy

Strategy A is the provisional preference.

It should be sufficient for WS6-C if the identity contract explicitly defines its stability boundary.

Zed SHALL determine whether identity is guaranteed:

Within one execution.
Across repeated executions of identical authored input.
Across recompilation of unchanged authored input.
Across member reordering.
Across persona-version changes.
Across alias renaming.
Across stage renaming.

Critical distinction

The Authority does not require an internal member ID to survive arbitrary authoring changes.

A renamed alias may legitimately establish a new authored reference identity.

What matters is that an unchanged authored member resolves consistently and that replay uses the recorded identity rather than recomputing an incompatible one.

5. Authored Alias Syntax and Resolution
5.1 Existing finding

The WS6-C design-readiness assessment established:

using ... as ... exists in uses blocks.
Member invocation rows do not currently support as.
InvocationAST and InvocationIR lack alias fields.
Uses-block aliases are currently resolved and discarded.
Runtime member keys use canonical names and positional indices.

These are accepted design inputs.

5.2 Proposed member syntax

Zed SHALL design the smallest compatible member-row extension.

Illustrative form:

persona Reviewer@1.0.0 as Rev(...)


This is not asserted to be valid current syntax.

The design SHALL specify:

Exact grammar production.
Alias position.
Identifier constraints.
AST representation.
IR representation.
Effective IR registry population.
Carriage into runtime.
Validation errors.
Backward compatibility.

5.3 Uses-block distinction

The design SHALL preserve the distinction between:

Uses-block alias: A lookup alias used during resolution.

Member alias: An authored execution-instance identity preserved into runtime and replay.

These SHALL NOT be conflated.

6. Uniform Multi-Instance Policy

The Authority proposes the following WS6-C policy.

M1. Multiple instances permitted

A stage MAY contain multiple instances of the same canonical persona if each instance has a unique authoritative member reference.

M2. Alias uniqueness

Explicit aliases SHALL be unique within the containing stage.

M3. Canonical-name collisions

An alias that creates ambiguity with another member's canonical-name reference SHALL be rejected or otherwise resolved under a single documented rule.

Preferred treatment: fail closed rather than silently shadow.

M4. Unaliased compatibility

Existing unaliased member identity behaviour SHALL remain supported unless a specific compatibility migration is authorised.

M5. Cross-stage reuse

The same alias MAY be reused in different stages.

M6. Chorus assemblies

The current chorus-assembly duplicate-persona restriction SHALL NOT be silently relaxed.

Zed SHALL propose whether uniformity requires:

Extending multi-instance support to chorus assemblies; or
Defining an explicit distinction between stage member instances and chorus assembly identities.

No cross-surface policy change is authorised by this design commission.

7. WS-3 Alias-Indexed Binding
7.1 Public reference contract

The intended public reference is:

${stages.Deliberate.members.Rev.outputs.0.statement}


The author SHALL NOT need to write:

${stages.Deliberate.members.<internal-id>.outputs.0.statement}

7.2 Resolution model

The preferred execution sequence is:

Parse the authored alias.
Resolve the alias in Effective IR.
Associate it with the stable member ID.
Dispatch the canonical persona.
Publish its result under the authoritative alias.
Preserve the member ID in provenance and journal identity.
Resolve WS-3 interpolation through the existing alias-keyed result map.

This keeps internal identity resolution outside the interpolator.

7.3 Indexed outputs

The design SHALL specify:

Zero-based output indices.
Stable ordering within the materialised output set.
Typed field access.
Invalid-index failure.
Missing-output failure.
Unknown-alias failure.
No silent canonical-name fallback.
Compatibility with existing single-output references.

The existing _lookup_path shall remain the binding traversal mechanism, extended only as necessary for sequence indexing.

8. R-28 Multiple-Output Materialisation

The Authority retains Option R as the preferred design.

Zed SHALL produce a complete materialisation contract covering:

Multiple JSON documents per invocation.
Authored minimum and maximum cardinality.
Per-document strict parsing.
Per-document CIET validation.
Stable output ordering.
Typed output preservation.
Alias and member-ID attribution.
Indexed WS-3 access.
Explicit invalid-output failures.
Single-output compatibility.
Selection behaviour over multiple outputs.
Journal and replay identity.

Output identity

The preferred conceptual identity is:

(member_id, output_index)


The output index SHALL identify a specific materialised output within the accepted output set.

Zed SHALL determine whether an additional output-schema identity is required.

9. Collective Provenance and Trace
9.1 Mandatory trace

The WS6-C design SHALL make the collective decision trace reconstructable.

Each member contribution should carry:

Stage identity.
Member ID.
Authored alias.
Canonical persona name/version.
Participant key.
Output index.
Materialisation status.
Governance eligibility.
Provider/model identity where evidenced.
Contribution value or journal reference.
Decision participation.
Selection status.
Explicit dissent or abstention, where authored.

9.2 Collective decision trace

The collective record SHALL identify:

Decision procedure.
Eligible members.
Excluded members and reasons.
Comparable decision field.
Agreement threshold.
Agreement result.
Dissent and abstention evidence.
Selected result or explicit non-success.
Member/output identities used.
Provenance and integrity references.

No inferred dissent, fabricated agreement or unsupported consensus classification is permitted.

10. EMR Journalling and Replay
10.1 Identity extension

The Authority directs Zed to design an extension of the accepted-output identity contract.

The preferred identity dimensions are:

execution_id
stage_id
member_id
authored_alias
canonical_persona_name
canonical_persona_version
output_index
input_hash
schema_identity


Zed SHALL determine which fields participate in the identity tuple and which remain provenance metadata.

The identity tuple must not become unnecessarily broad.

10.2 Journal requirements

The design SHALL preserve:

Canonical-JSON SHA-256 integrity.
Idempotent same-identity/same-digest writes.
Explicit conflict on same-identity/different-digest.
Deep-copy isolation.
Execution-scope isolation.
Existing member-level journal compatibility.

10.3 Replay requirements

Replay SHALL:

Resolve the recorded member instance.
Resolve the recorded output index.
Verify the expected identity.
Verify record integrity.
Revalidate governance before reuse.
Reject identity mismatch.
Reject missing or tampered records.
Reconstruct the recorded typed value.
Preserve alias-based references.
Avoid provider reinvocation.

Historical compatibility

Existing accepted-output records without alias/member-ID/output-index fields SHALL remain readable under an explicit legacy interpretation.

Zed SHALL propose the versioning and migration contract.

No silent reinterpretation of historical records is permitted.

11. WS6-C Decision Procedures

WS6-C SHALL remain non-privileged.

The scoped design SHALL cover:

first_non_empty.
unanimous_agreement.
majority_agreement.

Agreement SHALL operate over an explicitly authored, typed and comparable decision field.

The design SHALL define:

Field selection.
Eligible contribution population.
Equality semantics.
Abstention.
Dissent.
Thresholds.
Tie handling.
Insufficient agreement.
Explicit non-success.
Evidence attribution.

No Chairman, special Arbiter, weighted institutional vote or blocking veto is authorised.

The existing consensus engine SHALL remain unwired.

O-R10 activation authority remains reserved for the later implementation commission.

12. Certified-Surface Design Assessment

Zed SHALL reconcile the design against the WS6C-DR S1–S14 schedule.

Particular attention SHALL be given to:

Language and Effective IR
chord/grammar/Chord.g4
Generated Chord parser and lexer.
chord/parser/ast.py
chord/ir/builder.py
chord/ir/types.py
chord/ir/validator.py
chord/ir/effective_builder.py
chord/bootstrap/assembly_lowering.py

Runtime and binding
chorais/runtime/stage_executor.py
chorais/runtime/structured_consumption.py
chorais/runtime/persona_executor.py

EMR and replay
chorais/runtime/accepted_output_journal.py
chorais/runtime/replay_contract.py
chorais/runtime/replay_harness.py

Prohibited surfaces
cognition/consensus/engine.py
chorais/runtime/parallel_coordinator.py

No behavioural edit to any surface is authorised.

The design SHALL distinguish necessary changes from optional changes and identify every XM8-pinned surface.

13. Mandatory Design Acceptance Gates
Gate	Requirement
DES-C01	Member alias grammar fully specified
DES-C02	Effective IR registry schema specified
DES-C03	Stable member-ID strategy selected and justified
DES-C04	Registry scope and uniqueness established
DES-C05	Multi-instance policy reconciled
DES-C06	Alias/canonical collision rules specified
DES-C07	Alias propagation through lowering and runtime specified
DES-C08	WS-3 alias-indexed binding contract specified
DES-C09	R-28 materialisation contract specified
DES-C10	Output identity and ordering specified
DES-C11	Collective provenance and trace specified
DES-C12	EMR identity and integrity contract specified
DES-C13	Replay and historical compatibility specified
DES-C14	Non-privileged decision procedures specified
DES-C15	O-R10 and standing-pause boundaries preserved
DES-C16	Certified-surface schedule reconciled
DES-C17	Deterministic and live acceptance plan complete
DES-C18	WS6-D interface compatibility established
DES-C19	XM8 baseline verified unchanged
DES-C20	No behavioural implementation undertaken

DES-C01..DES-C20 SHALL be individually evidenced.

14. Required Design Deliverables

WS6C-DES-D01: Authored Member Alias Grammar and AST/IR Contract.

WS6C-DES-D02: Effective IR Member Registry Schema.

WS6C-DES-D03: Stable Member-ID Strategy Comparison and Selection.

WS6C-DES-D04: Multi-Instance and Collision Policy.

WS6C-DES-D05: Alias Propagation and Runtime Identity Contract.

WS6C-DES-D06: WS-3 Alias-Indexed Binding Contract.

WS6C-DES-D07: R-28 Multiple-Output Materialisation Contract.

WS6C-DES-D08: Output Identity, Ordering and Selection Semantics.

WS6C-DES-D09: Collective Provenance and Decision Trace.

WS6C-DES-D10: EMR Identity, Integrity and Journal Schema.

WS6C-DES-D11: Replay and Historical Compatibility.

WS6C-DES-D12: Non-Privileged Agreement Procedure Contract.

WS6C-DES-D13: Certified-Surface and XM8 Preservation Schedule.

WS6C-DES-D14: Deterministic, Negative-Path and Live Acceptance Plan.

WS6C-DES-D15: WS6-D Successor Interface Contract.

WS6C-DES-D16: Outstanding Authority Decisions and Implementation-Readiness Recommendation.

15. Mandatory Design Questions

Zed SHALL explicitly answer:

Can the registry be represented within existing Effective IR without creating a parallel identity subsystem?
What is the minimum stable member-ID contract?
Does a deterministic stage-and-alias-derived ID satisfy replay requirements?
Which changes should legitimately create a new member identity?
Can legacy unaliased members retain their accepted key behaviour?
How should two aliased instances of the same canonical persona be represented?
What collision policy avoids ambiguous references?
Can aliases be resolved before runtime dispatch without changing WS-3 interpolation?
Can indexed output binding use the existing resolver exclusively?
How should member-ID and output-index identity be represented in EMR?
Can historical journal records remain valid without migration?
Does the registry create any new frozen public API obligation?
Which certified surfaces genuinely require modification?
Can WS6-D add institutional roles without changing WS6-C member identity?
What is the smallest implementation sequence that preserves the accepted WS6-A/B baseline?

16. Fugue-Fast Execution Direction

Zed SHALL complete one bounded FM-M7 Fugue-Fast design cycle.

Authorised
Read-only architectural inspection.
Schema and contract design.
Static compatibility analysis.
Proposed fixture and test design.
Certified-surface impact assessment.
Additive governance recording.
Additive design evidence.

Not authorised
Grammar or parser modification.
Runtime modification.
Effective IR behavioural changes.
EMR schema modification.
Consensus-engine wiring.
Manifest modification.
Re-freeze.
WS6-D implementation.
Remote Git push.
New .fugue/work/ population.

The Executor SHALL stop and return if the design requires an unapproved architectural expansion.

17. Completion and Authority Return

Zed SHALL return:

WS6C-DES-D01..D16.
DES-C01..DES-C20 gate matrix.
Preferred registry schema.
Stable member-ID recommendation.
Alias and collision policy.
EMR/replay compatibility determination.
Updated certified-surface schedule.
Remaining Authority decisions.
Implementation-readiness classification.

Permitted classifications
PASS: Ready for implementation commission.
PASS WITH CONDITIONS: Ready subject to identified Authority decisions.
RETURN FOR ARCHITECTURAL ADJUDICATION: Fundamental design conflict.
BLOCKED: Insufficient evidence or preservation integrity.

No self-authorisation of implementation is permitted.

18. Recording Direction

Zed SHALL:

Record this commission verbatim.
Preserve predecessor instruments.
Preserve WS6-C0 and WS6C-DR evidence.
Record the Effective IR registry as the preferred design direction.
Record N-A1..N-A6 as design questions or determinations, as applicable.
Preserve all outstanding concerns.
Preserve the accepted XM8 baseline.
Append the design milestone to the session log.
Update Working State additively.
Return the consolidated design package.
Await the implementation commission.

No historical evidence may be retrospectively rewritten.

19. Final Authority Determination

D-1: WS6-C scoped architectural design is COMMISSIONED.

D-2: Effective IR member-identity registry is the PREFERRED ARCHITECTURE.

D-3: Authored aliases SHALL remain the PUBLIC REFERENCE IDENTITY.

D-4: Stable member IDs SHALL remain INTERNAL.

D-5: Deterministic member-ID derivation is PREFERRED, subject to design validation.

D-6: Indexed multiple-output addressing SHALL remain ALIAS-AWARE.

D-7: Existing WS-3 binding resolution SHALL remain AUTHORITATIVE.

D-8: EMR journalling and replay SHALL preserve member-instance and output identity.

D-9: WS6-C remains CHAIRMAN-FREE AND NON-PRIVILEGED.

D-10: Arbiter and institutional adjudication remain WS6-D SCOPED.

D-11: O-R10 and all thirteen standing pauses remain BINDING.

D-12: WS6-C behavioural implementation remains NOT AUTHORISED.

D-13: XM8 remains LOCKED AT 399 MEMBERS.

D-14: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: COMMISSION WS6-C SCOPED DESIGN AND EFFECTIVE IR MEMBER-IDENTITY REGISTRY ASSESSMENT

Identity architecture: Effective IR registry preferred
Public references: Authored aliases
Internal identities: Stable member-instance IDs
Multiple outputs: Alias-indexed, zero-based
Replay: Recorded identity and integrity, no provider reinvocation
WS6-C: Governed collective agreement, no Chairman
WS6-D: Institutional Arbiter and advanced adjudication
Consensus: Unwired, O-R10 binding
XM8: 399-member locked baseline
Behavioural implementation: Not authorised
Remote push: Not authorised

End of Authority Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01

---

Filing note: recorded verbatim by the Executor (Zed) at the start of the bounded read-only FM-M7 design cycle, 2026-12-17. Repository HEAD at recording: 6217047b1753cb224bf1e887cace9e41903f4dbe (unchanged, no commits). XM8 manifest independently recomputed at recording: 7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081, membership 399, locked, X.M.8 — exact match to the accepted preservation baseline cited in §Accepted preservation baseline. Recording is additive; no historical record rewritten; no remote push.
