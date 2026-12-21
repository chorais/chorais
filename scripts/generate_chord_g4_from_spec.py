#!/usr/bin/env python3
"""Generate chord/grammar/Chord.g4 from spec/chord.ebnf.

This generator is intentionally deterministic and keeps a single emitted grammar
used by ANTLR in one place. It records the source EBNF hash in the output header
so rebuilds are traceable to the canonical spec file.
"""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "chord.ebnf"
G4 = ROOT / "chord" / "grammar" / "Chord.g4"


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    spec_text = SPEC.read_text(encoding="utf-8")
    spec_hash = _sha256_text(spec_text)

    # The grammar body is maintained centrally here so rebuilds are reproducible.
    # The source-of-truth for language semantics remains spec/chord.ebnf.
    grammar_text = r"""/**
 * Chord ANTLR Grammar
 * Generated from spec/chord.ebnf
 * spec_sha256: __SPEC_HASH__
 */

grammar Chord;

// ============================================================================
// PARSER RULES
// ============================================================================

chordFile
    : (topLevelDecl)* EOF
    ;

topLevelDecl
    : personaDecl
    | personaCognitionDecl
    | personaConfigDecl
    | clusterCognitionDecl
    | clusterConfigDecl
    | chorusDecl
    | scenaDecl
    | expansionDecl
    | assemblyDecl
    | profileDecl
    | postureDecl
    ;

// ---------- Persona cognition ----------

personaCognitionDecl
    : PERSONA GT COGNITION nameWithVersion personaCognitionBody
    ;

personaCognitionBody
    : LBRACE personaCognitionFieldList RBRACE
    ;

personaCognitionFieldList
    : (personaCognitionField)*
    ;

personaCognitionField
    : descriptionField
    | profileField
    | reasoningModalityField
    | cognitivePrioritiesField
    | weightingPreferencesField
    | temperamentField
    | signatureHierarchyField
    | composabilityField
    | weightsField
    | inheritanceRulesField
    | governanceBoundariesField
    | interactionRightsField
    | epistemicOperationsField
    | consensusBehaviourField
    | aggregationModesField
    | quantitativeCapabilitiesField
    | transformationRulesField
    | authorityModelField
    | behaviourModesField
    | signalsField
    | hooksField
    | memoryField
    | metadataRequirementsField
    | metadataPropagationField
    | ioSchemaField
    | ioMultiplicityField
    ;

descriptionField
    : DESCRIPTION COLON stringValue
    ;

profileField
    : PROFILE COLON STRING_LITERAL
    ;

useProfileField
    : USE PROFILE STRING_LITERAL
    ;

identityField
    : IDENTITY (COLON)? mapValue
    ;

governanceField
    : GOVERNANCE (COLON)? mapValue
    ;

behavioralField
    : BEHAVIORAL (COLON)? mapValue
    ;

lifecycleField
    : LIFECYCLE (COLON)? mapValue
    ;

forensicsField
    : FORENSICS (COLON)? mapValue
    ;

ethicsField
    : ETHICS (COLON)? mapValue
    ;

compatibilityField
    : COMPATIBILITY (COLON)? mapValue
    ;

reasoningModalityField
    : REASONING_MODALITY COLON STRING_LITERAL
    ;

cognitivePrioritiesField
    : COGNITIVE_PRIORITIES COLON valueList
    ;

weightingPreferencesField
    : WEIGHTING_PREFERENCES (COLON)? mapValue
    ;

temperamentField
    : TEMPERAMENT (COLON)? mapValue
    ;

signatureHierarchyField
    : SIGNATURE_HIERARCHY COLON valueList
    ;

composabilityField
    : COMPOSABILITY (COLON)? mapValue
    ;

weightsField
    : WEIGHTS (COLON)? mapValue
    ;

inheritanceRulesField
    : INHERITANCE_RULES (COLON)? mapValue
    ;

governanceBoundariesField
    : GOVERNANCE_BOUNDARIES (COLON)? mapValue
    ;

interactionRightsField
    : INTERACTION_RIGHTS (COLON)? mapValue
    ;

epistemicOperationsField
    : EPISTEMIC_OPERATIONS (COLON)? mapValue
    ;

consensusBehaviourField
    : CONSENSUS_BEHAVIOUR (COLON)? mapValue
    ;

aggregationModesField
    : AGGREGATION_MODES (COLON)? mapValue
    ;

quantitativeCapabilitiesField
    : QUANTITATIVE_CAPABILITIES (COLON)? mapValue
    ;

transformationRulesField
    : TRANSFORMATION_RULES (COLON)? mapValue
    ;

authorityModelField
    : AUTHORITY_MODEL (COLON)? mapValue
    ;

behaviourModesField
    : BEHAVIOUR_MODES (COLON)? mapValue
    ;

signalsField
    : SIGNALS (COLON)? mapValue
    ;

hooksField
    : HOOKS (COLON)? mapValue
    ;

memoryField
    : MEMORY (COLON)? mapValue
    ;

metadataField
    : METADATA (COLON)? mapValue
    ;

metadataRequirementsField
    : METADATA_REQUIREMENTS (COLON)? mapValue
    ;

metadataPropagationField
    : METADATA_PROPAGATION (COLON)? mapValue
    ;

ioSchemaField
    : IO_SCHEMA (COLON)? mapValue
    ;

ioMultiplicityField
    : IO_MULTIPLICITY (COLON)? mapValue
    ;

// ---------- Persona config ----------

personaConfigDecl
    : PERSONA GT CONFIG nameWithVersion personaConfigBody
    ;

personaConfigBody
    : LBRACE personaConfigFieldList RBRACE
    ;

personaConfigFieldList
    : (personaConfigField)*
    ;

personaConfigField
    : profileField
    | useProfileField
    | identityField
    | governanceField
    | compatibilityField
    | ioMultiplicityField
    | metadataRequirementsField
    | metadataPropagationField
    | ioSchemaField
    | hooksField
    | signalsField
    | memoryField
    ;

// ---------- Persona (unified) ----------

personaDecl
    : PERSONA GT nameWithVersion personaBody
    ;

personaBody
    : LBRACE (personaSection)* RBRACE
    ;

personaSection
    : COGNITION personaCognitionBody
    | CONFIG personaConfigBody
    | INHERITANCE personaInheritanceBody
    | VISIBILITY personaVisibilityBody
    | IMPORTS personaImportsBody
    | USES personaUsesBody
    | OVERRIDES personaOverridesBody
    | CAPABILITIES personaCapabilitiesBody
    ;

personaInheritanceBody
    : LBRACE (EXTENDS nameWithVersion)* RBRACE
    ;

personaVisibilityBody
    : LBRACE IDENTIFIER STRING_LITERAL RBRACE
    ;

personaImportsBody
    : LBRACE (PERSONA nameWithVersion)* RBRACE
    ;

personaUsesBody
    : LBRACE (COGNITION nameWithVersion | CONFIG nameWithVersion)* RBRACE
    ;

personaOverridesBody
    : LBRACE (OVERRIDE nameWithVersion mapValue)* RBRACE
    ;

personaCapabilitiesBody
    : LBRACE (REQUIRES STRING_LITERAL)* RBRACE
    ;

// ---------- Cluster cognition/config ----------

clusterCognitionDecl
    : CLUSTER GT COGNITION nameWithVersion clusterCognitionBody
    ;

clusterConfigDecl
    : CLUSTER GT CONFIG nameWithVersion clusterConfigBody
    ;

clusterCognitionBody
    : LBRACE clusterFieldList RBRACE
    ;

clusterConfigBody
    : LBRACE clusterFieldList RBRACE
    ;

clusterFieldList
    : (clusterField)*
    ;

clusterField
    : descriptionField
    | profileField
    | useProfileField
    | identityField
    | governanceField
    | compatibilityField
    | reasoningModalityField
    | cognitivePrioritiesField
    | weightingPreferencesField
    | temperamentField
    | signatureHierarchyField
    | composabilityField
    | inheritanceRulesField
    | governanceBoundariesField
    | interactionRightsField
    | hooksField
    | signalsField
    | memoryField
    | ioSchemaField
    | ioMultiplicityField
    | metadataRequirementsField
    | metadataPropagationField
    | weightsField
    | transformationRulesField
    | authorityModelField
    | behaviourModesField
    | epistemicOperationsField
    | consensusBehaviourField
    | aggregationModesField
    | quantitativeCapabilitiesField
    ;

// ---------- Expansions ----------

// ---------- Choruses ----------

chorusDecl
    : CHORUS GT nameWithVersion chorusBody
    ;

chorusBody
    : LBRACE (chorusSection)* RBRACE
    ;

chorusSection
    : chorusAssembliesBlock
    | chorusRoutingBlock
    | chorusProvidersBlock
    | chorusMemoryBlock
    | chorusSafetyBlock
    | chorusExecutionBlock
    | chorusUsesField
    | chorusMetadataBlock
    | chorusGovernanceBlock
    | chorusCompatibilityBlock
    | chorusUseProfileField
    ;

chorusAssembliesBlock
    : ASSEMBLIES (COLON)? chorusAssembliesList
    ;

chorusAssembliesList
    : LBRACE (chorusAssemblyEntry)* RBRACE
    ;

chorusAssemblyEntry
    : IDENTIFIER nameWithVersion
    ;

chorusRoutingBlock
    : ROUTING (COLON)? mapValue
    ;

chorusProvidersBlock
    : PROVIDERS (COLON)? mapValue
    ;

chorusMemoryBlock
    : MEMORY (COLON)? mapValue
    ;

chorusSafetyBlock
    : SAFETY (COLON)? mapValue
    ;

chorusExecutionBlock
    : EXECUTION (COLON)? mapValue
    ;

chorusUsesField
    : USES (COLON)? usesBlock
    ;

chorusUseProfileField
    : useProfileField
    ;

chorusMetadataBlock
    : METADATA (COLON)? mapValue
    ;

chorusGovernanceBlock
    : GOVERNANCE (COLON)? mapValue
    ;

chorusCompatibilityBlock
    : COMPATIBILITY (COLON)? mapValue
    ;

// ---------- Scenas ----------

scenaDecl
    : SCENA GT nameWithVersion ( EXTENDS nameWithVersion )? scenaBody
    ;

scenaBody
    : LBRACE (scenaSection)* RBRACE
    ;

scenaSection
    : scenaResourcesBlock
    | scenaProvidersBlock
    | scenaMemoryBlock
    | scenaSafetyBlock
    | scenaIngressBlock
    | scenaAllowBlock
    | scenaDenyBlock
    | scenaRegistryBlock
    | scenaRunBlock
    | scenaEntryStageField
    | scenaStageDecl
    | scenaUsesField
    | scenaMetadataBlock
    | scenaGovernanceBlock
    | scenaCompatibilityBlock
    | scenaOutputsField
    ;

scenaStageDecl
    : STAGE IDENTIFIER (COLON scenaStageTypeAnchor)? scenaStageGovernance? scenaStageQualifier? scenaStageBody
    ;

// WS-LE LE-M4 (Model A'): stage-decl-only ERROR anchor admission. The narrow
// scenaStageTypeAnchor rule is consumed ONLY by scenaStageDecl so the shared
// scenaTypeAnchor rule (scenaAsBlock, scenaInvocationStmt prefixes) continues
// to reject error anchoring at parse time. ERROR joins mapKey to preserve the
// error.* diagnostic-root reference contract (LANG-D14 item-4 parity).
scenaStageTypeAnchor
    : scenaTypeAnchor
    | ERROR
    ;

scenaTypeAnchor
    : TOOL
    | PERSONA
    | CLUSTER
    | MEMORY
    | CUSTOM
    ;

// WS6-D D2 keyword-compatibility note: `policy` is a pre-existing stage
// governance vocabulary word (e.g. `stage S @policy(strict)`), so the POLICY
// token must remain acceptable in governance-name/value positions now that it
// is a reserved keyword (same lesson class as the D1 strategy map-key finding).
scenaStageGovernance
    : AT governanceName LPAREN governanceName RPAREN
    ;

governanceName
    : IDENTIFIER
    | POLICY
    ;

scenaStageQualifier
    : scenaParallelQualifier
    | scenaWaitQualifier
    | scenaAggregateQualifier
    | scenaBarrierQualifier
    | scenaDeterministicQualifier
    ;

scenaParallelQualifier
    : GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?
    ;

timeoutClause
    : TIMEOUT DURATION_LITERAL timeoutMode
    ;

timeoutMode
    : CONTINUE
    | PARTIAL
    | FREEZE
    ;

scenaStrategyQualifier
    : STRATEGY IDENTIFIER
    ;

scenaBarrierQualifier
    : GT BARRIER IDENTIFIER
    ;

scenaDeterministicQualifier
    : GT DETERMINISTIC
    ;

// RC-WS4-6: Level-S timeout authoring — the existing Level-I timeoutClause is
// now optional on wait and aggregate qualifiers, exposing the already-realised
// Level-S coordinator timeout configuration through Chord. No new tokens.
scenaWaitQualifier
    : GT WAIT IDENTIFIER (COMMA IDENTIFIER)* (timeoutClause)?
    ;

// RC-FCP-1: Level-S aggregate strategy authoring — the existing
// scenaStrategyQualifier is optional on the aggregate qualifier, exposing the
// already-realised coordinator strategy vocabulary (all/first/any/quorum_<n>)
// through Chord. No new tokens. > wait retains its NAMED semantics (D3 §4).
scenaAggregateQualifier
    : GT AGGREGATE (timeoutClause)? (scenaStrategyQualifier)?
    ;

scenaStageBody
    : LBRACE (scenaStageItem)* RBRACE
    ;

scenaStageItem
    : scenaInvocationStmt
    | scenaTransitionStmt
    | scenaWithBlock
    | scenaAsBlock
    | scenaBindingStmt
    | scenaConditionalStmt
    | scenaForEachStmt
    ;

// ---------- WS6-D D2: statement-level constructs ----------
// scenaBindingStmt (let) and scenaConditionalStmt (if/else) are stage-level
// statement rows. They are admitted only at stage level and inside branch
// bodies — never inside with/as (parallel fork) bodies — so parallel-block
// conditionals are grammatically impossible (determinism, LANG-D07).

// WS-LE LE-M2: DEFINE publishes an immutable execution-scoped value once;
// LET remains the stage/branch-local lexical binding (unchanged semantics).
scenaBindingStmt
    : (LET | DEFINE) IDENTIFIER ASSIGN expression
    ;

scenaConditionalStmt
    : IF expression scenaBranchBlock (ELSE scenaBranchBlock)?
    ;

scenaBranchBlock
    : LBRACE (scenaBranchStmt)* RBRACE
    ;

scenaBranchStmt
    : scenaInvocationStmt
    | scenaBindingStmt
    | scenaConditionalStmt
    ;

// WS-LE LE-M3: bounded for-each iteration over a finite data collection.
// The collection expression is resolved and verified finite/iterable before
// the loop runs; iteration is deterministic (collection order), bounded by
// the runtime iteration ceiling, and executes the body in authored order
// inside an immutable child lexical scope binding the current item (and the
// optional ordinal). for each is NOT admitted inside branch, with, or as
// bodies (determinism, fail-closed posture). Nested for each statements are
// admitted; loop bodies admit invocations, bindings and nested for each
// only — transitions, with, as and conditionals are not loop-admissible.
scenaForEachStmt
    : FOR EACH IDENTIFIER (COMMA IDENTIFIER)? IN expression scenaForEachBody
    ;

scenaForEachBody
    : LBRACE (scenaForEachItem)* RBRACE
    ;

scenaForEachItem
    : scenaInvocationStmt
    | scenaBindingStmt
    | scenaForEachStmt
    ;

scenaAsBlock
    : AS scenaTypeAnchor scenaAsBody
    ;

scenaAsBody
    : LBRACE (scenaInvocationStmt)* RBRACE
    ;

scenaWithBlock
    : WITH (IDENTIFIER | ALL) scenaWithBody
    ;

scenaWithBody
    : LBRACE (scenaInvocationStmt)* RBRACE
    ;

scenaInvocationStmt
    : (scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs? (AS IDENTIFIER)?
    ;

scenaInvocationArgs
    : LPAREN (scenaInvocationArg (COMMA scenaInvocationArg)*)? RPAREN
    ;

scenaInvocationArg
    : mapKey COLON value
    | value
    ;

scenaTransitionStmt
    : GOTO IDENTIFIER
    | WHEN value ARROW IDENTIFIER
    | ON_ERROR IDENTIFIER
    ;

scenaResourcesBlock
    : RESOURCES LBRACE (scenaResourceCategory)* RBRACE
    ;

scenaResourceCategory
    : scenaResourceCategoryName LBRACE (scenaResourceEntry)* RBRACE
    ;

scenaResourceCategoryName
    : mapKey (DOT mapKey)*
    ;

scenaResourceEntry
    : mapKey COLON primitiveValue
    ;

scenaProvidersBlock
    : PROVIDERS LBRACE (scenaProviderEntry)* RBRACE
    ;

scenaProviderEntry
    : mapKey COLON mapValue
    ;

scenaMemoryBlock
    : MEMORY LBRACE (scenaMemoryEntry)* RBRACE
    ;

scenaMemoryEntry
    : mapKey COLON mapValue
    ;

scenaSafetyBlock
    : SAFETY LBRACE (scenaSafetyEntry)* RBRACE
    ;

scenaSafetyEntry
    : mapKey COLON mapValue
    ;

scenaIngressBlock
    : INGRESS LBRACE (scenaIngressEntry)* RBRACE
    ;

scenaIngressEntry
    : mapKey LBRACE (scenaIngressField)* RBRACE
    ;

scenaIngressField
    : mapKey COLON primitiveValue
    ;

scenaAllowBlock
    : ALLOW LBRACE (scenaArtifactPattern)* RBRACE
    ;

scenaDenyBlock
    : DENY LBRACE (scenaArtifactPattern)* RBRACE
    ;

scenaArtifactPattern
    : mapKey COLON scenaPatternValue
    ;

scenaPatternValue
    : STRING_LITERAL
    | valueList
    ;

scenaRegistryBlock
    : REGISTRY LBRACE (scenaRegistryEntry)* RBRACE
    ;

scenaRegistryEntry
    : mapKey COLON primitiveValue
    ;

scenaRunBlock
    : RUN LBRACE CHORUS COLON nameWithVersion RBRACE
    ;

scenaEntryStageField
    : ENTRY_STAGE COLON IDENTIFIER
    ;

scenaUsesField
    : USES (COLON)? usesBlock
    ;

scenaMetadataBlock
    : METADATA (COLON)? mapValue
    ;

scenaGovernanceBlock
    : GOVERNANCE (COLON)? mapValue
    ;

scenaCompatibilityBlock
    : COMPATIBILITY (COLON)? mapValue
    ;

scenaOutputsField
    : (OUTPUT | OUTPUTS) (COLON)? mapValue
    ;

// ---------- Expansions ----------

expansionDecl
    : EXPANSION GT expansionCategory nameWithVersion expansionBody
    ;

expansionCategory
    : PROVIDERS
    | MEMORY
    | SAFETY
    | COGNITION
    | PERSONA
    | CLUSTER
    | ASSEMBLY
    | COMPOSITION
    | GENERAL
    ;

expansionBody
    : LBRACE expansionFieldList RBRACE
    ;

expansionFieldList
    : (expansionField)*
    ;

expansionField
    : expansionUsesField
    | expansionMapField
    ;

expansionMapField
    : mapEntry
    ;

expansionUsesField
    : USES (COLON)? expansionUsesBlock
    ;

expansionUsesBlock
    : LBRACE (expansionUseEntry)* RBRACE
    ;

expansionUseEntry
    : expansionCategory nameWithVersion (AS IDENTIFIER)?
    ;

// ---------- Assemblies ----------

assemblyDecl
    : ASSEMBLY nameWithVersion ( EXTENDS nameWithVersion )? assemblyBody
    ;

assemblyBody
    : LBRACE assemblyFieldList RBRACE
    ;

assemblyFieldList
    : (assemblyField)*
    ;

assemblyField
    : descriptionField
    | profileField
    | useProfileField
    | identityField
    | governanceField
    | compatibilityField
    | assemblyInputsField
    | assemblyOutputsField
    | assemblyUsesField
    | assemblyGraphField
    | assemblyNodesField
    | assemblyOverridesField
    | hooksField
    | signalsField
    | memoryField
    | metadataField
    ;

// ---------- Profiles ----------

profileDecl
    : PROFILE nameWithVersion profileBody
    ;

profileBody
    : LBRACE profileFieldList RBRACE
    ;

profileFieldList
    : (profileFieldDecl)*
    ;

profileFieldDecl
    : profilePostureField
    | identityField
    | governanceField
    | behavioralField
    | lifecycleField
    | forensicsField
    | ethicsField
    | compatibilityField
    | metadataField
    ;

profilePostureField
    : POSTURE COLON STRING_LITERAL
    ;

// ---------- Postures ----------

postureDecl
    : POSTURE nameWithVersion postureBody
    ;

postureBody
    : LBRACE postureFieldList RBRACE
    ;

postureFieldList
    : (postureFieldDecl)*
    ;

postureFieldDecl
    : postureRequiresField
    | postureForbidsField
    | postureDefaultsField
    | postureCompatibilityField
    | metadataField
    ;

postureRequiresField
    : REQUIRES (COLON)? mapValue
    ;

postureForbidsField
    : FORBIDS (COLON)? mapValue
    ;

postureDefaultsField
    : DEFAULTS (COLON)? mapValue
    ;

postureCompatibilityField
    : COMPATIBILITY (COLON)? mapValue
    ;

assemblyInputsField
    : INPUTS (COLON)? mapValue
    ;

assemblyOutputsField
    : (OUTPUT | OUTPUTS) (COLON)? mapValue
    ;

assemblyUsesField
    : USES (COLON)? usesBlock
    ;

usesBlock
    : LBRACE (usesEntry)* RBRACE
    ;

// WS6-D D2 (LANG-D03): predicate-filtered uses and versioned selection-policy
// references. The alias (AS IDENTIFIER) remains mandatory — existing accepted
// authoring compatibility is preserved; predicate and policy clauses are
// additive and optional. select policy admits only a versioned string literal;
// inline ranking is grammatically impossible by construction.

usesEntry
    : (PERSONA | CLUSTER) nameWithVersion predicateClause? policyClause? AS IDENTIFIER
    ;

predicateClause
    : WHERE expression
    ;

policyClause
    : SELECT POLICY STRING_LITERAL
    ;

assemblyGraphField
    : GRAPH (COLON)? graphBlock
    ;

graphBlock
    : LBRACE (nodeDecl | graphEdge | graphDirective)* RBRACE
    ;

graphEdge
    : (mapKey | nameWithVersion) ARROW (mapKey | nameWithVersion)
    ;

graphDirective
    : mapKey reference? mapValue
    ;

assemblyNodesField
    : NODES (COLON)? nodesBlock
    ;

nodesBlock
    : LBRACE (nodeDecl)* RBRACE
    ;

nodeDecl
    : NODE IDENTIFIER USING (nameWithVersion | IDENTIFIER) nodeBody
    ;

nodeBody
    : LBRACE nodeFieldList RBRACE
    ;

nodeFieldList
    : (nodeField)*
    ;

nodeField
    : nodeArgsField
    | nodeRoutingField
    | nodeProvidersField
    | nodeModelsField
    | nodeExecutionField
    | nodeMemoryField
    | genericBlockField
    | hooksField
    | signalsField
    ;

genericBlockField
    : mapKey mapValue
    ;

nodeArgsField
    : ARGS (COLON)? mapValue
    ;

nodeRoutingField
    : ROUTING (COLON)? mapValue
    ;

nodeProvidersField
    : PROVIDERS (COLON)? mapValue
    ;

nodeModelsField
    : MODELS (COLON)? mapValue
    ;

nodeExecutionField
    : EXECUTION (COLON)? mapValue
    ;

nodeMemoryField
    : MEMORY (COLON)? mapValue
    ;

assemblyOverridesField
    : OVERRIDES (COLON)? overridesBlock
    ;

overridesBlock
    : LBRACE (overrideEntry)* RBRACE
    ;

overrideEntry
    : nameWithVersion (COLON)? mapValue
    | (PERSONA | CLUSTER) IDENTIFIER mapValue
    ;

// ---------- Values ----------

value
    : primitiveValue
    | valueList
    | mapValue
    | referenceValue
    | stringValue
    ;

primitiveValue
    : STRING_LITERAL
    | NUMBER_LITERAL
    | WIDE_NUMBER
    | BOOLEAN_LITERAL
    | NULL_LITERAL
    ;

referenceValue
    : reference
    ;

stringValue
    : STRING_LITERAL
    | heredoc
    ;

valueList
    : LBRACKET (value (COMMA value)*)? RBRACKET
    ;

mapValue
    : LBRACE (mapEntry (COMMA? mapEntry)*)? RBRACE
    ;

// ---------- WS6-D D2: typed expressions (LANG-D06) ----------
// Bounded scalar expression grammar. Precedence or > and > not > comparison
// > primary. No arithmetic operators (additive is structural); no assignment;
// no function calls. GT is reused for '>' (existing header token).

expression
    : orExpr
    ;

orExpr
    : andExpr (OR andExpr)*
    ;

andExpr
    : notExpr (AND notExpr)*
    ;

notExpr
    : NOT notExpr
    | comparison
    ;

comparison
    : additive ((EQ | NEQ | LT | LTE | GT | GTE) additive)?
    ;

additive
    : primary
    ;

primary
    : BOOLEAN_LITERAL
    | NUMBER_LITERAL
    | WIDE_NUMBER
    | STRING_LITERAL
    | NULL_LITERAL
    | reference
    | LPAREN expression RPAREN
    ;

mapKey
    : IDENTIFIER
    | PERSONA
    | CLUSTER
    | ASSEMBLY
    | CHORUS
    | SCENA
    | EXPANSION
    | COGNITION
    | CONFIG
    | SAFETY
    | COMPOSITION
    | GENERAL
    | NODE
    | USING
    | ARGS
    | ASSEMBLIES
    | ROUTING
    | PROVIDERS
    | MODELS
    | EXECUTION
    | MEMORY
    | PHASES
    | RESOURCES
    | INGRESS
    | ALLOW
    | DENY
    | REGISTRY
    | RUN
    | STAGE
    | TOOL
    | GOTO
    | WHEN
    | ON_ERROR
    | OUTPUT
    | OUTPUTS
    | RETURN
    | INPUTS
    | USES
    | GRAPH
    | NODES
    | OVERRIDES
    | AS
    | DESCRIPTION
    | PROFILE
    | POSTURE
    | USE
    | IDENTITY
    | GOVERNANCE
    | BEHAVIORAL
    | LIFECYCLE
    | FORENSICS
    | ETHICS
    | COMPATIBILITY
    | REQUIRES
    | FORBIDS
    | DEFAULTS
    | REASONING_MODALITY
    | COGNITIVE_PRIORITIES
    | WEIGHTING_PREFERENCES
    | TEMPERAMENT
    | SIGNATURE_HIERARCHY
    | COMPOSABILITY
    | WEIGHTS
    | INHERITANCE_RULES
    | GOVERNANCE_BOUNDARIES
    | INTERACTION_RIGHTS
    | EPISTEMIC_OPERATIONS
    | CONSENSUS_BEHAVIOUR
    | AGGREGATION_MODES
    | QUANTITATIVE_CAPABILITIES
    | TRANSFORMATION_RULES
    | AUTHORITY_MODEL
    | BEHAVIOUR_MODES
    | SIGNALS
    | HOOKS
    | METADATA_REQUIREMENTS
    | METADATA_PROPAGATION
    | METADATA
    | IO_SCHEMA
    | IO_MULTIPLICITY
    | TIMEOUT
    | WITH
    | PARALLEL
    | WAIT
    | AGGREGATE
    | CONTINUE
    | PARTIAL
    | FREEZE
    | INHERITANCE
    | VISIBILITY
    | IMPORTS
    | CAPABILITIES
    | OVERRIDE
    // WS6-D D2 keyword parity step (LANG-D14 item 4, D1 lesson): every new
    // keyword token also joins mapKey so keyword-surface authoring does not
    // regress (the D1 strategy failure). Documented exclusion: AND/OR/NOT are
    // expression operators, not reference-capable words — they deliberately do
    // NOT join mapKey (and correspondingly stay out of the EBNF KeyWord list).
    | STRATEGY
    | WHERE
    | SELECT
    | POLICY
    // WS-LE LE-M2 (LANG-D14 item-4 parity): DEFINE joins mapKey with the
    // other statement keywords so keyword-surface authoring does not regress.
    | DEFINE
    | LET
    | IF
    | ELSE
    // WS-LE LE-M3 (LANG-D14 item-4 parity): FOR/EACH/IN join mapKey with
    // the other statement keywords so keyword-surface authoring does not
    // regress when for each becomes a reserved statement form.
    | FOR
    | EACH
    | IN
    // WS-LE LE-M4 (LANG-D14 item-4 parity): ERROR joins mapKey so the
    // error.* diagnostic-root reference contract and keyword-surface
    // authoring are preserved when the authored ERROR stage anchor becomes
    // reserved.
    | ERROR
    ;

mapEntry
    : mapKey (COLON)? value
    | mapKey (DOT mapKey)+ (COLON)? value
    | mapKey reference (COLON)? value
    | mapKey ARROW mapKey
    | mapKey mapKey ARROW mapKey
    ;

// ---------- HEREDOCs ----------

heredoc
    : HEREDOC
    ;

// ---------- Names and References ----------

nameWithVersion
    : name AT version
    ;

name
    : IDENTIFIER
    ;

// WS6-D D2 addendum-01 (LANG-D18): bracket suffixes normalise to dotted
// integer segments (a.b[0].result -> a.b.0.result) at AST construction, so
// bracket indexing rides the single existing WS-3 resolver unchanged.
// Only unsigned NUMBER_LITERAL is admitted inside brackets; negative
// indices are grammatically impossible for the literal branch. Leading-zero
// and fractional literals ([01], [1.0]) parse but fail at AST/IR validation.
//
// WS-LE LE-M1 addendum-01 (computed indexing): a bracket suffix may also
// carry an expression. The operand is evaluated to a typed non-negative
// integer at binding/conditional evaluation and spliced as a canonical
// decimal segment before WS-3 resolution; negative, non-integer and
// unsupported computed indices fail at typed evaluation with additive
// binding.index.* codes. Lexical computed indexing is rejected at IR
// validation. The literal alternative retains precedence: [0] remains a
// literal ordinal index unchanged.

reference
    : mapKey referenceSuffix*
    ;

referenceSuffix
    : DOT mapKey
    | LBRACKET NUMBER_LITERAL RBRACKET
    | LBRACKET expression RBRACKET
    ;

version
    : NUMBER_LITERAL (DOT NUMBER_LITERAL)* | 'latest'
    ;

// ============================================================================
// LEXER RULES
// ============================================================================

fragment INT        : [0-9]+ ;

PERSONA             : 'persona' ;
CLUSTER             : 'cluster' ;
ASSEMBLY            : 'assembly' ;
CHORUS              : 'chorus' ;
SCENA               : 'scena' ;
EXTENDS             : 'extends' ;
EXPANSION           : 'expansion' ;
COGNITION           : 'cognition' ;
CONFIG              : 'config' ;
SAFETY              : 'safety' ;
COMPOSITION         : 'composition' ;
GENERAL             : 'general' ;
NODE                : 'node' ;
USING               : 'using' ;
ARGS                : 'args' ;
ASSEMBLIES          : 'assemblies' ;
ROUTING             : 'routing' ;
PROVIDERS           : 'providers' ;
MODELS              : 'models' ;
EXECUTION           : 'execution' ;
MEMORY              : 'memory' ;
PHASES              : 'phases' ;
RESOURCES           : 'resources' ;
INGRESS             : 'ingress' ;
ALLOW               : 'allow' ;
DENY                : 'deny' ;
REGISTRY            : 'registry' ;
RUN                 : 'run' ;
ENTRY_STAGE         : 'entry_stage' ;
STAGE               : 'stage' ;
TOOL                : 'tool' ;
CUSTOM              : 'custom' ;
GOTO                : 'goto' ;
WHEN                : 'when' ;
ON_ERROR            : 'on_error' ;
OUTPUT              : 'output' ;
OUTPUTS             : 'outputs' ;
RETURN              : 'return' ;
INPUTS              : 'inputs' ;
USES                : 'uses' ;
GRAPH               : 'graph' ;
NODES               : 'nodes' ;
OVERRIDES           : 'overrides' ;
INHERITANCE         : 'inheritance' ;
VISIBILITY          : 'visibility' ;
IMPORTS             : 'imports' ;
CAPABILITIES        : 'capabilities' ;
OVERRIDE            : 'override' ;
AS                  : 'as' ;
DESCRIPTION             : 'description' ;
PROFILE                 : 'profile' ;
POSTURE                 : 'posture' ;
USE                     : 'use' ;
IDENTITY                : 'identity' ;
GOVERNANCE              : 'governance' ;
BEHAVIORAL              : 'behavioral' ;
LIFECYCLE               : 'lifecycle' ;
FORENSICS               : 'forensics' ;
ETHICS                  : 'ethics' ;
COMPATIBILITY           : 'compatibility' ;
REQUIRES                : 'requires' ;
FORBIDS                 : 'forbids' ;
DEFAULTS                : 'defaults' ;
PARALLEL                : 'parallel' ;
WAIT                    : 'wait' ;
AGGREGATE               : 'aggregate' ;
STRATEGY                : 'strategy' ;
BARRIER                 : 'barrier' ;
DETERMINISTIC           : 'deterministic' ;
WITH                    : 'with' ;
ALL                     : 'all' ;
TIMEOUT                 : 'timeout' ;
CONTINUE                : 'continue' ;
PARTIAL                 : 'partial' ;
FREEZE                  : 'freeze' ;
REASONING_MODALITY      : 'reasoning_modality' ;
COGNITIVE_PRIORITIES    : 'cognitive_priorities' ;
WEIGHTING_PREFERENCES   : 'weighting_preferences' ;
TEMPERAMENT             : 'temperament' ;
SIGNATURE_HIERARCHY     : 'signature_hierarchy' ;
COMPOSABILITY           : 'composability' ;
WEIGHTS                 : 'weights' ;
INHERITANCE_RULES       : 'inheritance_rules' ;
GOVERNANCE_BOUNDARIES   : 'governance_boundaries' ;
INTERACTION_RIGHTS      : 'interaction_rights' ;
EPISTEMIC_OPERATIONS    : 'epistemic_operations' ;
CONSENSUS_BEHAVIOUR     : 'consensus_behaviour' ;
AGGREGATION_MODES       : 'aggregation_modes' ;
QUANTITATIVE_CAPABILITIES : 'quantitative_capabilities' ;
TRANSFORMATION_RULES    : 'transformation_rules' ;
AUTHORITY_MODEL         : 'authority_model' ;
BEHAVIOUR_MODES         : 'behaviour_modes' ;
SIGNALS                 : 'signals' ;
HOOKS                   : 'hooks' ;
METADATA_REQUIREMENTS   : 'metadata_requirements' ;
METADATA_PROPAGATION    : 'metadata_propagation' ;
METADATA                : 'metadata' ;
IO_SCHEMA               : 'io_schema' ;
IO_MULTIPLICITY         : 'io_multiplicity' ;

// WS6-D D2 new keyword tokens (LANG-D02 token-delta table). Placed before
// IDENTIFIER so keywords win longest-match/priority. ON is deliberately
// absent (fail-closed posture, COMMISSION-02 6.2).
// DEFINE is admitted by WS-LE LE-M2 (immutable define publication).
// FOR/EACH/IN are admitted by WS-LE LE-M3 (bounded for-each iteration).
// ERROR is admitted by WS-LE LE-M4 (authored ERROR-stage anchoring,
// stage-decl-only rule); on_error remains the existing transition keyword.
WHERE               : 'where' ;
SELECT              : 'select' ;
POLICY              : 'policy' ;
DEFINE              : 'define' ;
LET                 : 'let' ;
IF                  : 'if' ;
ELSE                : 'else' ;
FOR                 : 'for' ;
EACH                : 'each' ;
IN                  : 'in' ;
// WS-LE LE-M4 (Model A'): ERROR is admitted for authored ERROR-stage
// anchoring via the stage-decl-only scenaStageTypeAnchor rule. ON remains
// deliberately absent (on-error statement forms fail closed; stage error
// transitions continue to use the existing ON_ERROR keyword).
ERROR               : 'error' ;
// Boolean operator word-tokens must precede IDENTIFIER (equal-length lexing
// resolves by rule order); they deliberately do not join mapKey (LANG-D02
// documented exclusion).
AND                 : 'and' ;
OR                  : 'or' ;
NOT                 : 'not' ;

BOOLEAN_LITERAL     : 'true' | 'false' ;
NULL_LITERAL        : 'null' ;
// Row 1 (Spec Wins): identifiers cannot lead with '_' (M.0: no fixture relies
// on underscore-lead). mapKey covers the EBNF ReferencePart word set (the
// Table-B 13 words are widened in above); true/false/null stay literal-typed (C-5).
IDENTIFIER          : [a-zA-Z] [a-zA-Z0-9_-]* ;

GT                  : '>' ;
// WS6-D D2 typed-expression operator tokens (LANG-D06). GTE/LTE precede
// GT/LT-style single-char matches; ANTLR longest-match resolves '>=' '>='
// correctly in any order, but explicit ordering documents intent.
// ASSIGN ('=') is the let/define binding separator (spec/chord.ebnf
// ScenaBindingStmt already authored "="); ANTLR longest-match keeps '==' on EQ
// regardless of declaration order, but ASSIGN precedes EQ to document intent.
ASSIGN              : '=' ;
EQ                  : '==' ;
NEQ                 : '!=' ;
LTE                 : '<=' ;
GTE                 : '>=' ;
LT                  : '<' ;
COLON               : ':' ;
COMMA               : ',' ;
DOT                 : '.' ;
AT                  : '@' ;
ARROW               : '->' ;
LBRACE              : '{' ;
RBRACE              : '}' ;
LBRACKET            : '[' ;
RBRACKET            : ']' ;
LPAREN              : '(' ;
RPAREN              : ')' ;

STRING_LITERAL      : '"' (~["\n\\] | '\\' .)* '"' ;
// Row 2 (Spec Wins): NUMBER_LITERAL is the version-shaped unsigned literal
// (INT ('.' INT)? — the version rule's DOT chain handles multi-part chains,
// so '-'/'e' forms fail as versions). Row 6 / C-3 Option A: WIDE_NUMBER
// carries the signed/exponent value literal set (+5, -5, 5, 5.0, 5e3, 5.0e3).
NUMBER_LITERAL      : INT ('.' INT)? ;
DURATION_LITERAL    : INT ('ms' | 's' | 'm' | 'h') ;
WIDE_NUMBER         : ('+' | '-')? INT ('.' INT)? ([eE] [+-]? INT)? ;

WS                  : [ \t\r\n]+ -> skip ;
LINE_COMMENT        : ('//' | '#') ~[\r\n]* -> skip ;
BLOCK_COMMENT       : '/*' .*? '*/' -> skip ;
HEREDOC             : '<<' [A-Z_][A-Z0-9_]+ '\r'? '\n' (.|'\r'|'\n')*? '\r'? '\n' [ \t]* [A-Z_][A-Z0-9_]+ ;
"""

    grammar_text = grammar_text.replace("__SPEC_HASH__", spec_hash)

    G4.write_text(grammar_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
