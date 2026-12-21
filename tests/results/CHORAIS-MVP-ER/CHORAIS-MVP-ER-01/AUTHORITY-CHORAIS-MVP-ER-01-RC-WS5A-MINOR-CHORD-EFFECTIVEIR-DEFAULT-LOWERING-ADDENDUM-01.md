# AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-MINOR-CHORD-EFFECTIVEIR-DEFAULT-LOWERING-ADDENDUM-01

The default-resolution assessment should explicitly examine Minor Chord → Full EffectiveIR expansion. This is potentially the correct architectural location for applying defaults, rather than introducing special-case provider resolution inside the runtime.

The key question is whether a simplified Chord can be expanded into a complete, deterministic, governance-compatible EffectiveIR using existing lowering machinery, while preserving the distinction between authored values, inherited defaults and future GOV-supplied configuration.

The following addendum extends the existing analytical commission without authorising implementation.

AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-MINOR-CHORD-EFFECTIVEIR-DEFAULT-LOWERING-ADDENDUM-01
Minor Chord Expansion, Default Materialisation, Canonical EffectiveIR and Future GOV Compatibility

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-02
Concern: RC-WS5A-TOOL-BINDING-01
Classification: Additive analytical scope clarification
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## 1. Purpose

The Authority extends the default-resolution analytical commission to examine how Minor Chord documents are expanded into complete EffectiveIR representations, particularly where provider/model defaults and other omitted configuration must be supplied.

The investigation SHALL determine whether default resolution belongs primarily within the existing Chord expansion/lowering process rather than being implemented as ad hoc runtime fallback.

The intended architectural principle is:

A Minor Chord should be capable of expanding into a fully attributable EffectiveIR using authorised defaults and existing lowering contracts, without introducing a separate execution engine or bypassing governance.

This is an analytical objective, not a declaration that the current implementation already supports it.

## 2. Mandatory Lowering-Pipeline Investigation

Zed SHALL trace the actual existing pipeline from authored Chord to executable representation.

At minimum, inspect:

Source parsing.
AST construction.
Minor Chord classification or recognition, if implemented.
Desugaring and shorthand expansion.
Default-value resolution.
Profile/posture reference handling.
IR construction.
EffectiveIR materialisation.
Provider/model binding.
Governance admission.
Runtime execution.

For each stage, record:

Existing implementation location.
Accepted input/output contract.
Whether omitted values can be supplied.
Whether defaults are currently applied.
Whether the operation is deterministic.
Whether provenance survives transformation.
Whether the stage is covered by regression tests.

Do not infer an implemented Minor Chord expansion capability merely because the architecture describes one.

## 3. Minor Chord Versus Full Chord

The assessment SHALL establish:

Question	Required determination
Minor Chord definition	Existing formal or operational definition
Full Chord definition	Required complete execution representation
Expansion boundary	Where omitted declarations are materialised
Defaults ownership	Which component supplies omitted values
Canonical output	Whether both forms produce equivalent EffectiveIR
Execution	Whether both use the same governed runtime
Failure behaviour	What happens when required defaults are unavailable
Required distinction

Zed SHALL separate:

Already implemented
Partially implemented
Documented but not implemented
Proposed future capability

No new Minor Chord language form is authorised.

## 4. Default Materialisation into EffectiveIR

Zed SHALL determine whether defaults can be resolved and materialised before execution, producing explicit provider/model identities in EffectiveIR.

Required evidence

For each defaulted value, the proposed contract SHALL identify:

Original authored expression or omission.
Default source.
Configuration scope.
Precedence.
Resolved value.
Effective provider/model identity.
Applicable governance boundary.
Provenance reference.
Configuration version or digest, where available.
Replay behaviour.
Essential rule

A defaulted provider/model SHALL NOT remain an ambiguous symbolic reference at the execution boundary if the accepted runtime requires a concrete identity.

This does not prohibit late binding where an existing authorised contract explicitly requires it.

The assessment must identify the actual accepted binding boundary rather than impose a new one.

## 5. Canonical EffectiveIR Equivalence

The assessment SHALL consider whether two semantically equivalent documents can produce equivalent executable EffectiveIR.

Example

Minor Chord:

// Illustrative only
scena SkyRun {
    stage Explain {
        prompt: "Why is the sky blue?"
    }
}


Fully explicit Chord:

// Illustrative structural equivalent
scena SkyRun {
    providers {
        ollama: {
            backend: "ollama"
            model: "gemma4:12b"
        }
    }

    stage Explain {
        provider: "ollama"
        model: "gemma4:12b"
        prompt: "Why is the sky blue?"
    }
}


These examples are conceptual and SHALL NOT be treated as currently accepted grammar.

Required determination

Zed SHALL assess:

Whether the same canonical execution semantics result.
Whether governance admission is equivalent.
Whether resolved provider/model identities match.
Whether authored-versus-defaulted provenance remains distinguishable.
Whether EffectiveIR digests should match or preserve origin-specific differences.
Whether replay can reproduce the original effective configuration.

Semantic equivalence does not require byte-identical source provenance.

## 6. Profile/Posture and Future GOV Integration

The investigation SHALL identify the smallest future-compatible interface through which GOV could eventually influence default materialisation.

Potential inputs include:

Active profile identity.
Applicable posture identity.
Authorised provider/model candidates.
Configuration version.
Default-selection source.
Override restrictions.

However:

No GOV policy engine is authorised.
No new posture evaluator is authorised.
No model-level authorisation policy is authorised.
No profile inheritance system is authorised.
No new configuration precedence is established by this addendum.

The assessment SHALL distinguish between selection data and governance authority.

EffectiveIR expansion must not turn a supplied default into an implicit permission grant.

## 7. Required Analytical Demonstrations
MC-IR-F01..F10
Fixture	Required demonstration
F01	Existing Minor Chord recognition established or absence confirmed
F02	Existing shorthand/desugaring path identified
F03	Existing defaults injection point identified
F04	Existing EffectiveIR construction path traced
F05	Explicit provider/model lowering traced
F06	Omitted provider/model handling traced
F07	Default provenance carriage assessed
F08	Minor-versus-explicit semantic equivalence assessed
F09	Governance and replay implications assessed
F10	Minimum compatible implementation seam recommended

These may be demonstrated through code inspection, existing fixtures and deterministic read-only probes.

No production-source changes are authorised.

## 8. Additional Acceptance Gates
MC-IR-AC01..AC12
Gate	Required result
AC01	Minor Chord contract identified
AC02	Full Chord/EffectiveIR contract identified
AC03	Actual lowering pipeline mapped
AC04	Existing defaults injection points established
AC05	Provider/model materialisation boundary established
AC06	Explicit-versus-default precedence assessed
AC07	Canonical EffectiveIR equivalence assessed
AC08	Authored/defaulted provenance distinction preserved
AC09	Governance admission boundary preserved
AC10	Replay determinism assessed
AC11	Future GOV hooks minimised
AC12	Minimum implementation recommendation integrated with RC-WS5A

MC-IR-AC01..AC12 require 12/12 evidenced assessments.

A gate may PASS by establishing that a capability is absent, incomplete or reserved for future work.

## 9. Required Deliverables

MC-IR-D01: Minor Chord and Full Chord Contract Inventory.

MC-IR-D02: Authored Chord → EffectiveIR Pipeline Map.

MC-IR-D03: Default Injection and Provider/Model Materialisation Assessment.

MC-IR-D04: Canonical EffectiveIR Equivalence and Provenance Assessment.

MC-IR-D05: GOV/Posture Forward-Compatibility Boundary.

MC-IR-D06: MC-IR-F01..F10 Evidence.

MC-IR-D07: MC-IR-AC01..AC12 Acceptance Matrix.

MC-IR-D08: Integrated Minimum Remediation Recommendation.

The parent commission's implementation recommendation SHALL incorporate these findings.

## 10. Scope Restrictions

This addendum SHALL NOT authorise:

New Minor Chord grammar.
Parser regeneration.
New EffectiveIR schema.
Runtime fallback behaviour.
Provider/model substitution.
New default namespaces.
Profile/posture enforcement.
GOV implementation.
Product-source modification.
XM8 re-freeze.
M7 re-pin.
Standing-pause exceptions.
FCQR mutation.
Remote push.

The analysis SHALL prefer existing lowering and configuration contracts wherever possible.

## 11. Recording Direction

Zed SHALL:

Record this addendum verbatim alongside the parent commission.
Verify the current baseline.
Trace the actual Minor Chord → EffectiveIR pipeline.
Execute MC-IR-F01..F10 as evidence-only demonstrations.
Complete MC-IR-AC01..AC12.
Produce MC-IR-D01..D08.
Integrate findings into DR-D16.
Preserve all existing governance and execution contracts.
Return the combined analytical assessment.
STOP before implementation.
## 12. Authority Determinations

D-1: Minor Chord → EffectiveIR default-lowering analysis is ADDED TO THE PARENT COMMISSION.

D-2: Default materialisation before execution SHALL be assessed as the preferred architectural hypothesis, not assumed as an existing capability.

D-3: Minor and explicit Chord SHALL be assessed for equivalent governed execution semantics.

D-4: Authored and defaulted values must remain distinguishable in provenance.

D-5: Future GOV/profile/posture integration SHALL be considered only through minimum necessary interfaces.

D-6: The analysis SHALL remain focused on closing RC-WS5A-TOOL-BINDING-01.

D-7: No grammar, runtime, EffectiveIR schema or GOV implementation is authorised.

D-8: XM8, M7, standing pauses and FCQR remain unchanged.

D-9: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE MINOR CHORD → EFFECTIVEIR DEFAULT-LOWERING ANALYSIS AS AN ADDENDUM TO RC-WS5A ASSESSMENT

Parent commission: ACTIVE ANALYTICAL SCOPE
Minor Chord: ANALYSIS ONLY
EffectiveIR: EXISTING CONTRACT PRESERVED
Default materialisation: INVESTIGATION AUTHORISED
GOV: RESERVED
MVP/ECOS-F: PRIORITY
ECOS-G: FUTURE ENTRY PRESERVED
Remote push: NOT AUTHORISED

End of Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-MINOR-CHORD-EFFECTIVEIR-DEFAULT-LOWERING-ADDENDUM-01

Drafting rationale

This addendum makes the lowering boundary explicit because it may offer a cleaner solution than runtime-level aliases or fallback rules.

It also adds an important test of architectural coherence: can a simplified Chord and an explicitly configured Chord produce equivalent governed execution behaviour, with clear provenance for how each value was obtained?

That gives Zed a concrete investigation target while keeping the implementation boundary narrow and the wider GOV programme deferred.
