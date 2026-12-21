# AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-02

The revised commission should be remediation-directed, but analysis-only. Its primary obligation is to establish the smallest safe correction for RC-WS5A-TOOL-BINDING-01, not to launch a general configuration or governance redesign.

The broader opportunity is important: Chorais should eventually support simpler Chord files that inherit appropriate defaults, while retaining the explicit provider/model declarations demonstrated by sky_blue.chord. But that opportunity must remain subordinate to the immediate programme objective: complete MVP, progress through ECOS-F and prepare for ECOS-G without prematurely opening GOV.

The following instrument replaces the earlier analytical draft. It incorporates the expanded defaults-usability analysis while imposing a strict boundary against architectural expansion.

AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-02
Default Provider/Model Resolution, Minimal Chord Compatibility and Bounded Future Governance Integration

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Concern: RC-WS5A-TOOL-BINDING-01
Classification: Remediation-directed architectural assessment, evidence-only
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Supersedes: Previous draft AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-01.

Programme priority: MVP completion → ECOS-F completion → ECOS-G entry.

GOV implementation: NOT AUTHORISED.

## 1. Authority Intent

The Authority commissions a bounded investigation into the provider/model default-resolution problem exposed by MVP-R2.

The investigation SHALL seek a practical correction to the current production CLI failure while establishing only those architectural boundaries necessary to avoid conflict with future profile, posture and governance capabilities.

The Authority's intention is:

Resolve the present default-provider binding deficiency using the smallest sound implementation contract, while preserving a credible integration path for future GOV capabilities.

Do not implement GOV prematurely.

Do not turn a bounded MVP correction into a general configuration framework.

Do not introduce a second execution or governance architecture.

Preserve the programme's ability to complete MVP and ECOS-F before opening ECOS-G.

The assessment SHALL produce an actionable implementation recommendation, not merely a catalogue of possible future designs.

## 2. Governing Context

The assessment SHALL preserve:

WS5-A/B/C provider/model materialisation contracts.
WS-3 reference resolution and binding.
WS-7 governance admission and evidence integrity.
W7-M5 model-attribution and provenance contracts.
MVP-R2 explicit tool-stage anchoring.
FM-M9 production-surface conformance.
Existing Chord grammar, IR and execution semantics.
Existing profile/posture declarations.
XM8, M7 and all standing-pause restrictions.
Existing EMR and recorded-replay guarantees.

The assessment SHALL remain independent of W7-M6 implementation.

No W7-M6 certified-surface authority is inherited by this commission.

## 3. Immediate Problem to Resolve

The currently recorded production failure is:

runtime.binding.provider_not_found

The affected MVP-R2 examples use a provider reference resembling:

provider_id: "provider.default"


The Authority does not accept, without further evidence, that the dot inside this quoted string causes a grammar failure.

Zed SHALL establish whether:

"provider.default" is simply an unregistered literal provider identity.
The intended default provider exists under another registered identity.
An existing default-selection mechanism is available but not propagated.
Provider declarations and tool-stage resolution use incompatible scopes.
Existing interpolation can express the intended default.
A configuration or governance restriction is responsible.
Mandatory diagnostic distinction

Zed SHALL distinguish:

Parsing: Is the authored syntax accepted?
Lowering: Is the intended provider reference preserved?
Configuration: Is a default provider actually defined?
Binding: Is the provider resolved to an existing registration?
Admission: Is the resolved provider authorised?
Execution: Does the authorised provider execute?
Provenance: Is the effective selection recorded?

A runtime provider-not-found error SHALL NOT be represented as proof of a parser defect.

## 4. Primary Remediation Objective

The assessment SHALL identify the minimum correction capable of making the affected shipped examples work through the ordinary production CLI.

The preferred solution SHALL:

Preserve existing valid Chord files.
Preserve explicit provider/model selection.
Reuse existing configuration and binding machinery where possible.
Avoid new grammar syntax unless demonstrably necessary.
Avoid introducing implicit provider substitution.
Preserve governance admission and refusal.
Preserve model-attribution provenance.
Preserve deterministic recorded replay.
Require no new provider transport.
Minimise XM8 and certified-surface impact.
Remediation hierarchy

Zed SHALL investigate solutions in this order:

R1. Existing configuration correction

Determine whether the failure can be resolved by correcting provider registration, declaration or reference using existing supported syntax.

R2. Existing defaults mechanism

Determine whether an existing default-provider or model-selection mechanism can be reused without behavioural changes.

R3. Narrow resolution integration

If an existing default is available but not propagated into tool-stage binding, identify the smallest integration seam.

R4. Minimal new defaults contract

Only if R1–R3 are insufficient, propose a narrowly scoped typed default-resolution contract.

R5. Grammar or broader architectural change

Treat as an exceptional last resort requiring separate Authority approval.

The existence of a more elegant future architecture is not sufficient justification for choosing R4 or R5.

## 5. Existing Defaults Inventory

Zed SHALL inspect the current Chorais implementation for:

Default provider configuration.
Default model configuration.
Provider-specific model defaults.
Capability-specific defaults.
CLI-supplied defaults.
Environment-derived defaults.
Runtime constructor defaults.
Registry-defined defaults.
Authored Chord defaults.
Existing implicit fallback.
Existing configuration inheritance.

For each discovered mechanism, record:

Property	Required evidence
Owner	Component responsible
Source	Where the value originates
Scope	Execution, stage, provider, application or other
Precedence	Relationship to explicit declarations
Mutability	Whether it can change during execution
Admission	Existing governance check
Provenance	Whether the selected value is recorded
Replay	Whether historical selection is preserved
Availability	Whether the mechanism works through the production CLI

Do not infer a default from an example or test fixture.

## 6. sky_blue.chord Reference Analysis

The supplied sky_blue.chord 1.txt SHALL serve as the concrete authoring-complexity reference.

It demonstrates explicit selection across:

Assembly node provider/model.
Chorus provider declaration.
Scena provider registration.
Profile/posture declaration.
Persona declaration.
Memory configuration.
Runtime provider endpoint.

The example uses ollama and gemma4:12b, with CHORAIS_OLLAMA_ENDPOINT required for provider execution.

Required assessment

Zed SHALL identify which declarations are:

Essential to authored intent.
Required by the grammar.
Required by runtime execution.
Required by current governance.
Duplicated for compatibility.
Candidates for default resolution.
Reserved for future GOV.

The assessment SHALL explain whether a simpler equivalent can be authored using the current language and runtime.

If not, it SHALL identify the exact missing capability.

Restriction

No simplified Chord grammar is commissioned.

The purpose is to establish a future-compatible simplification path, not implement a new language variant.

## 7. Progressive Chord Authoring

The Authority establishes a provisional design objective:

Chord should support progressive disclosure of execution complexity.

Three conceptual authoring levels SHALL be assessed.

Level	Intended experience
Minimal Chord	Express intent; rely on authorised configuration
Configured Chord	Express intent with selected overrides
Explicit Chord	Specify full provider/model and execution configuration

These are authoring experiences, not separate runtime modes.

All three SHOULD ultimately lower into the same canonical governed execution representation.

Required determination

Zed SHALL establish:

Which levels are supported today.
Which can be supported through existing defaults.
Which require new language features.
Which require future GOV semantics.
Which should remain deferred until after MVP/ECOS-F.

No new authoring level is authorised for implementation by this commission.

## 8. Profile and Posture Boundary

Existing Chord files contain declarations such as:

profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: {
        postures ["chorais@1.0.0"]
    }
}


The presence of this syntax does not establish that profiles currently supply runtime configuration or that postures implement model-level admission.

Zed SHALL inspect the actual grammar, IR and runtime treatment.

Future GOV ownership

The following remain reserved:

Profile activation and inheritance.
Posture policy evaluation.
Organisation-level policy.
Provider/model eligibility policy.
Governance-controlled default selection.
Profile override permissions.
Cross-profile compatibility.
Policy-driven provider fallback.
General configuration-policy inheritance.
Posture-controlled model substitution.
Near-term permitted design consideration

The assessment MAY recommend an interface through which a future profile or posture system could:

Supply a default candidate.
Supply configuration provenance.
Supply a versioned configuration identity.
Restrict eligibility through an authorised admission mechanism.
Preserve selection evidence for replay.

These are proposed integration points only.

No GOV policy implementation is authorised.

## 9. Default Selection Versus Governance Admission

The assessment SHALL preserve the following conceptual distinction.

Operation	Responsibility
Default resolution	Select a candidate provider/model
Provider registration	Establish available runtime provider identity
Model resolution	Establish effective model identity
Governance admission	Determine whether execution is permitted
Provenance	Record what was selected and why
Replay	Preserve historical selection and evidence
Binding principles

P-1: Defaults do not grant authority.

P-2: Explicit selections must not silently become default selections.

P-3: A governance refusal must not trigger unauthorised fallback.

P-4: A missing default must fail explicitly.

P-5: A provider/model mismatch must remain attributable.

P-6: Recorded replay must not silently re-resolve current defaults.

P-7: Model-level admission must not be represented as implemented if only provider-level admission exists.

P-8: Existing profile/posture declarations must retain their current semantics.

## 10. Default Scope and Capability Selection

The assessment SHALL distinguish:

General default provider.
General default model.
Provider-specific default model.
Capability-specific default provider.
Capability-specific default model.
Explicit stage-level provider/model.
Tool-specific provider requirements.

This matters because a text-generation model is not automatically suitable for embeddings, retrieval, image generation or other capabilities.

Required decision

Zed SHALL determine whether the immediate tool-binding problem can be solved with an existing provider default without implementing a general capability-selection framework.

Capability-aware defaults are an architectural consideration, not a new MVP requirement unless proven necessary for the specific production gap.

## 11. Configuration Precedence

Zed SHALL document the precedence currently implemented.

It SHALL then propose the minimum future-compatible precedence contract.

The proposal SHALL address:

Explicit authored selection.
Explicit CLI/execution configuration.
Existing runtime defaults.
Provider-specific defaults.
Future profile-associated defaults.
Missing configuration.
Governance refusal.

The proposal SHALL distinguish selection precedence from policy precedence.

A lower-trust authored or environment-derived value must not override a higher-trust governance restriction.

Important restriction

The assessment SHALL NOT establish a new universal precedence hierarchy merely because it appears architecturally desirable.

Only currently implemented behaviour may be described as operational.

Future precedence changes must be separately commissioned.

## 12. Minimum GOV-Compatible Hooks

Zed SHALL assess whether the near-term correction should preserve or introduce any of the following contracts:

H-1: Resolution source

The runtime can distinguish:

Explicit authored selection.
CLI/execution configuration.
Existing runtime default.
Future profile-supplied selection.
H-2: Resolved identity

The effective provider/model identity is available before the relevant invocation.

H-3: Governance handoff

The resolved candidate passes through the existing authorised admission boundary.

H-4: Provenance

The selected identity and resolution source can be recorded without fabricating policy evidence.

H-5: Replay

Recorded execution retains the effective identity without consulting changed current defaults.

H-6: Future profile/posture integration

The resolution boundary can accept a future governed configuration source without redefining provider identity.

Mandatory minimisation

For each hook, Zed SHALL classify it as:

ALREADY PRESENT
REUSABLE WITH NO CHANGE
MINIMAL NEAR-TERM ADDITION
DEFER TO GOV
NOT REQUIRED

Do not implement a hook merely to prepare for hypothetical future requirements.

## 13. Design Alternatives

Zed SHALL compare at least five options.

Option	Description
A	Correct existing provider declarations/references
B	Reuse an existing default-resolution path
C	Integrate existing defaults into tool-stage binding
D	Introduce a narrow typed default-resolution contract
E	Defer to a broader GOV/profile configuration architecture

Each SHALL be assessed against:

Root-cause coverage.
Production CLI success.
Existing grammar compatibility.
Runtime blast radius.
XM8 impact.
Governance integrity.
Replay determinism.
Provenance.
Future GOV compatibility.
MVP/ECOS-F schedule impact.
Selection rule

Recommend the least invasive option that actually closes the production gap.

Do not select an option solely because it provides the most future flexibility.

## 14. Mandatory Evidence Fixtures

The analytical sweep SHALL use safe, deterministic tests or read-only execution probes.

DR-F01..F12
Fixture	Required demonstration
F01	Quoted "provider.default" parses as a string
F02	Literal provider lookup behaviour established
F03	Existing provider registration behaviour established
F04	Existing default-provider source identified or confirmed absent
F05	Existing default-model source identified or confirmed absent
F06	Ordinary CLI failure reproduced
F07	Existing valid provider configuration tested
F08	Existing interpolation/default reference behaviour established
F09	Explicit provider selection precedence established
F10	Governance refusal preserved
F11	W7-M5 provenance/replay implications established
F12	Minimum viable correction demonstrated or precisely scoped

F12 may PASS through a deterministic proof of feasibility where implementation is not authorised.

No live provider invocation is required for this analytical assessment.

## 15. Acceptance Gates
DR-AC01..DR-AC24
Gate	Required result
AC01	Root cause evidenced
AC02	Parser versus binding distinction established
AC03	Existing defaults inventoried
AC04	Existing profile/posture semantics established
AC05	Existing interpolation capabilities established
AC06	Provider registration ownership established
AC07	Model selection ownership established
AC08	Current precedence documented
AC09	Governance admission boundary verified
AC10	Model-level authorisation limitation recorded
AC11	Replay determinism assessed
AC12	W7-M5 provenance compatibility assessed
AC13	sky_blue.chord authoring-complexity analysis completed
AC14	Minimal Chord feasibility assessed
AC15	Configured Chord feasibility assessed
AC16	Explicit Chord compatibility preserved
AC17	Cross-layer default propagation assessed
AC18	Capability-specific defaults considered
AC19	Five alternatives compared
AC20	GOV-reserved responsibilities identified
AC21	Minimum near-term hooks classified
AC22	XM8/M7 and standing-pause impact assessed
AC23	FM-M9 production-conformance closure path established
AC24	Minimum implementation recommendation returned

24/24 evidenced assessments required.

A gate may PASS by documenting a genuine absence, limitation or deferred dependency.

## 16. Required Deliverables

DR-D01: Root-Cause and Failure-Reproduction Evidence.

DR-D02: Existing Defaults and Configuration Inventory.

DR-D03: Profile/Posture Grammar, IR and Runtime Assessment.

DR-D04: WS-3 Interpolation and Binding Assessment.

DR-D05: Provider/Model Registration and Selection Contract.

DR-D06: sky_blue.chord Authoring-Complexity Assessment.

DR-D07: Minimal/Configured/Explicit Chord Feasibility.

DR-D08: Default Precedence and Capability Scope.

DR-D09: Security and Governance Boundary Assessment.

DR-D10: W7-M5 Provenance and EMR Replay Compatibility.

DR-D11: GOV Forward-Compatibility Hook Register.

DR-D12: Five-Option Comparison and Blast-Radius Assessment.

DR-D13: DR-F01..F12 Evidence.

DR-D14: DR-AC01..AC24 Acceptance Matrix.

DR-D15: FM-M9 Production-Conformance Closure Proposal.

DR-D16: Minimum Implementation Commission Recommendation.

## 17. Required Implementation Recommendation

The final recommendation SHALL be sufficiently specific to support a separate implementation commission.

It SHALL identify:

Preferred option.
Exact root cause addressed.
Minimum changed surfaces.
Existing SHA-256 and XM8 membership.
Whether grammar changes are required.
Whether runtime behaviour changes.
Whether new default syntax is necessary.
Governance admission implications.
Provenance/replay implications.
Required regression population.
Expected production CLI acceptance.
Residual GOV dependencies.
Explicitly deferred enhancements.
Rollback approach.
Implementation scope ceiling

The proposed implementation SHALL be limited to closing RC-WS5A-TOOL-BINDING-01 and any inseparable configuration-resolution contract required to do so safely.

A broader defaults framework, simplified Chord language or GOV integration must be proposed separately.

## 18. Stop Conditions

Zed SHALL stop and return if:

The investigation requires modifying product source.
A grammar/parser change appears necessary.
A frozen contract would require amendment.
Provider fallback semantics would change.
Governance admission would be weakened.
A new policy engine becomes necessary.
Existing profile/posture semantics would change.
Model-level authorisation would need implementation.
Replay would require current configuration rediscovery.
A protected surface would require unauthorised modification.
The investigation expands beyond MVP/ECOS-F needs.
An unexplained preservation discrepancy is discovered.

A stop condition SHALL be recorded with the minimum proposed exception or successor authority.

## 19. Recording and Authority Return

Zed SHALL:

Record this commission verbatim.
Verify the current baseline.
Inspect existing defaults and configuration contracts.
Reproduce the reported failure.
Execute DR-F01..F12.
Complete DR-AC01..AC24.
Produce DR-D01..D16.
Recommend the smallest production-conformant correction.
Identify only indispensable future GOV hooks.
Record deferred scope explicitly.
Append the assessment to the session log and active tranche.
Return GREEN / AMBER / RED.
Request IMPLEMENT / HOLD / RETURN / STOP.
STOP before implementation.
## 20. Final Authority Determinations

D-1: The revised default-resolution assessment is COMMISSIONED.

D-2: Closure of RC-WS5A-TOOL-BINDING-01 is the primary objective.

D-3: The root cause must be established before selecting a remedy.

D-4: Existing configuration and binding mechanisms take precedence over new architecture.

D-5: Minimal, configured and explicit Chord authoring SHALL be assessed, not implemented.

D-6: Existing profile/posture semantics remain unchanged.

D-7: Future GOV integration SHALL be accommodated only through indispensable, narrowly scoped hooks.

D-8: Defaults supply candidates; governance controls admission.

D-9: No implicit provider/model substitution is authorised.

D-10: W7-M5 provenance and replay determinism remain binding.

D-11: The recommendation SHALL minimise impact on MVP and ECOS-F completion.

D-12: W7-M6 proceeds independently.

D-13: No grammar, parser, runtime, XM8, M7, FCQR or standing-pause modification is authorised.

D-14: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE BOUNDED DEFAULT-RESOLUTION AND GOV FORWARD-COMPATIBILITY ASSESSMENT

RC-WS5A-TOOL-BINDING-01: REMEDIATION ANALYSIS AUTHORISED
Minimal Chord: FEASIBILITY ONLY
Defaults: EXISTING MECHANISMS FIRST
Profiles/Postures: PRESERVED
GOV: RESERVED
MVP/ECOS-F: PRIORITY
ECOS-G: FUTURE ENTRY PRESERVED
W7-M6: INDEPENDENT
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instrument.

AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-02

Drafting rationale

This revision makes three substantive changes.

It prioritises an actual fix. The assessment must identify the minimum correction that makes the shipped examples executable through the ordinary CLI, rather than treating default resolution as an open-ended architectural study.
It accommodates simpler Chord authoring. sky_blue.chord becomes a concrete case study for identifying avoidable configuration duplication, without commissioning a new language variant.
It protects programme boundaries. GOV remains deferred, future integration hooks are considered only where necessary, and the work cannot expand into a general defaults framework.

The governing principle is deliberately narrow:

Fix the current binding gap. Preserve the future governance boundary. Keep Chorais moving towards MVP, ECOS-F completion and ECOS-G entry.
