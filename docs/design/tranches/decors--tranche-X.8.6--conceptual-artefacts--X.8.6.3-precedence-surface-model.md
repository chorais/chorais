# Restored from Fugue Archive

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Source: archive/fugue_docs/decors/tranche-X.8.6/conceptual-artefacts/X.8.6.3-precedence-surface-model.md

# X.8.6.3 Precedence Surface Model

Tranche: X.8.6 (Precedence Authoritative Mode)
Grounding: Method B (technical-first)
Alignment Sources: Day-0 DECOR, DECOR Update 01, Preamble, Preamble Interpretation, Implementer ingress analyses (X.8.6.1, X.8.6.2)

## 1. Purpose and Scope

This artefact defines the complete conceptual model of precedence surfaces for X.8.6 under strict authoritative mode.

It defines:
- evaluator surfaces
- metadata surfaces
- compatibility surfaces
- security surfaces
- federation surfaces
- behavioural matrix surfaces
- evaluator-result semantics (dominant, fallback, suppressed, ambiguous, escalate)
- metadata normalisation model
- provider/persona/node normalisation model
- suppressed and ambiguous propagation rules
- structured escalation metadata

It does not define precedence ordering rules. Ordering formalisation is explicitly deferred to X.8.6.4.

## 2. Authoritative-Mode Concept

Authoritative mode is the requirement that precedence processing resolves each arbitration context to one of two terminal outcomes:
- a single authoritative resolved outcome
- escalate

There are no multi-authoritative terminal states.

## 3. Precedence Surface Topology

Precedence operates across six conceptual surfaces without introducing new evaluator categories or new evaluator families.

### 3.1 Evaluator Surface

Definition:
The evaluator surface is the set of evaluator-produced decision signals and diagnostics entering precedence arbitration.

Contains:
- evaluator identity and category labels
- evaluator decision signal payloads
- evaluator diagnostic payloads
- evaluator provenance lineage
- evaluator-supplied contextual qualifiers

Role in model:
- provides arbitration candidates
- provides conflict evidence
- provides traceable evaluator lineage

### 3.2 Metadata Surface

Definition:
The metadata surface is the cross-evaluator metadata envelope used to contextualise and constrain evaluator signals.

Contains:
- governance metadata
- security metadata
- federation metadata
- compatibility metadata
- evaluator operational metadata
- lifecycle and provenance metadata

Role in model:
- constrains interpretation of evaluator outputs
- provides key-level conflict context
- provides normalisation inputs before arbitration

### 3.3 Compatibility Surface

Definition:
The compatibility surface expresses capability, parameter, environment, lifecycle, and contradiction conditions that determine viability of candidate outcomes.

Contains:
- capability-compatibility conditions
- parameter-compatibility conditions
- environment-compatibility conditions
- version/deprecation compatibility conditions
- lifecycle compatibility conditions
- contradiction declarations

Role in model:
- filters and annotates candidate viability
- contributes incompatibility conflict signals
- contributes ambiguity causes where compatibility is unresolved

### 3.4 Security Surface

Definition:
The security surface expresses trust boundaries, immutability boundaries, operation-permission boundaries, and workspace-boundary security controls.

Contains:
- posture and trust assertions
- trust-chain integrity assertions
- immutability assertions
- workspace isolation assertions
- remote execution security constraints
- provenance trust assertions

Role in model:
- constrains admissibility of candidate outcomes
- contributes suppression or escalation causes on boundary violations
- contributes required trace evidence for unresolved security conflicts

### 3.5 Federation Surface

Definition:
The federation surface expresses locality, node trust, federated workspace boundaries, and federated operation constraints.

Contains:
- locality constraints
- federated-node admissibility constraints
- federated trust constraints
- federated workspace-boundary constraints
- federated operation/replay constraints

Role in model:
- constrains distributed candidate admissibility
- contributes suppression causes for disallowed federated candidates
- contributes escalation evidence when federated conflicts are irreducible

### 3.6 Behavioural Matrix Surface

Definition:
The behavioural matrix surface is the downstream behavioural decision surface that consumes only precedence-resolved authoritative outcomes.

Contains:
- behavioural matrix input envelope for resolved outcomes
- behavioural matrix execution constraints
- behavioural matrix trace and outcome records

Role in model:
- receives only resolved outcomes or explicit escalation handoff
- never receives unresolved ambiguity payloads
- remains execution-downstream of precedence arbitration

## 4. Evaluator-Result Semantics Model

X.8.6 introduces five evaluator-result semantic states. These are result semantics only and do not create new evaluator categories.

### 4.1 dominant

Meaning:
A candidate result is designated as authoritative within the current arbitration context.

Model effect:
- eligible to become the single resolved outcome
- must retain full lineage and surface references

### 4.2 fallback

Meaning:
A candidate result is valid but non-primary, usable only when no dominant result can be resolved from admissible candidates.

Model effect:
- remains latent while dominant resolution is possible
- may become resolved outcome only after dominant path non-viability is established

### 4.3 suppressed

Meaning:
A candidate result is intentionally excluded from resolved-outcome candidacy due to conflict, inadmissibility, or boundary constraints.

Model effect:
- excluded from behavioural-matrix input
- retained in trace context for explainability and escalation reporting

### 4.4 ambiguous

Meaning:
A candidate set remains materially conflicting after required normalisation and conflict processing, with no unique resolved candidate established.

Model effect:
- blocks direct behavioural-matrix handoff
- requires either disambiguation or escalation

### 4.5 escalate

Meaning:
The arbitration context cannot be resolved to a single authoritative outcome under authoritative-mode constraints.

Model effect:
- terminal unresolved state
- must emit structured escalation metadata
- hands off to escalation governance pathway (X.8.7)

## 5. Metadata Normalisation Model

Metadata normalisation is required before precedence arbitration to satisfy determinism and cross-provider reproducibility.

### 5.1 Objectives

- produce a canonical metadata envelope for each arbitration context
- remove representation variance that is semantically irrelevant
- make key conflicts explicit and auditable
- preserve all required lineage and source attribution

### 5.2 Normalisation Stages

1. Metadata intake
- collect all relevant metadata fragments from evaluator, governance, compatibility, security, federation, and lifecycle/provenance contexts.

2. Canonical shaping
- map metadata into canonical namespaces and canonical key forms.

3. Type and representation canonicalisation
- canonicalise scalar/sequence/mapping representations where semantically equivalent.

4. Key collision surfacing
- detect same-key, divergent-value collisions and classify by collision type.

5. Override-explicitness conversion
- convert implicit cross-surface override situations into explicit conflict or suppression annotations.

6. Canonical envelope emission
- emit a single normalised metadata envelope plus explicit collision registry and lineage map.

### 5.3 Output Contract

The normalisation output conceptually includes:
- canonical_metadata_envelope
- metadata_collision_registry
- metadata_lineage_map
- metadata_normalisation_diagnostics

## 6. Provider/Persona/Node Normalisation Model

Cross-runtime divergence is normalised before final arbitration to prevent source-order bias.

### 6.1 Provider Normalisation

Purpose:
Neutralise provider-origin representation differences while preserving semantic differences.

Conceptual operations:
- provider identity canonicalisation
- candidate deduplication by semantic identity
- provider divergence classification (representation vs semantic)
- preservation of provider lineage in normalised candidate set

### 6.2 Persona Normalisation

Purpose:
Normalise persona-scoped evaluator signals so persona context is preserved without introducing persona-order bias.

Conceptual operations:
- persona context projection into canonical fields
- persona conflict classification
- persona-equivalent candidate consolidation
- preservation of persona lineage for all consolidated candidates

### 6.3 Node Normalisation

Purpose:
Normalise distributed-node signal variance in federated contexts.

Conceptual operations:
- node identity canonicalisation
- node-boundary admissibility projection
- node divergence classification (trust, boundary, operation)
- preservation of node lineage for escalation and audit

### 6.4 Combined Normalised Candidate Set

Provider, persona, and node normalisation produce a single conceptual output:
- normalised_candidate_set
- divergence_registry
- lineage_registry

This output is the admissible input space for final precedence resolution.

## 7. Suppressed and Ambiguous Propagation Rules

### 7.1 Suppressed Propagation Rules

A suppressed result:
- must be excluded from resolved-outcome selection
- must not be propagated as behavioural-matrix executable input
- must remain visible in trace and escalation context
- may contribute as explanatory context for fallback viability decisions

### 7.2 Ambiguous Propagation Rules

An ambiguous state:
- must block behavioural-matrix execution handoff
- must trigger disambiguation attempt within precedence context boundaries
- must transition to escalate if ambiguity remains unresolved
- must preserve all conflicting candidate and metadata lineage

### 7.3 Behavioural Matrix Boundary Rule

The behavioural matrix surface may receive only:
- a single resolved authoritative outcome
- or an explicit escalation handoff descriptor

Suppressed and ambiguous payloads are non-admissible behavioural-matrix execution inputs.

## 8. Structured Escalation Metadata Model

Escalation metadata is mandatory whenever terminal state is escalate.

### 8.1 Model Purpose

- make unresolved arbitration deterministic to inspect
- preserve complete conflict and lineage evidence
- support X.8.7 escalation governance without reconstruction ambiguity

### 8.2 Required Escalation Metadata Components

1. Escalation identity
- escalation_id
- arbitration_context_id
- tranche_and_model_version

2. Conflict participants
- conflicting_evaluator_identities
- conflicting_surface_types
- candidate_identity_set

3. Conflict evidence
- conflicting_metadata_keys
- unresolved_compatibility_conditions
- unresolved_security_conditions
- unresolved_federation_conditions
- unresolved_behavioural-admissibility conditions

4. Normalisation evidence
- metadata_collision_registry_snapshot
- provider_persona_node_divergence_snapshot
- normalisation_diagnostics_snapshot

5. State evidence
- suppressed_candidate_registry
- ambiguous_candidate_registry
- fallback_candidate_registry
- dominant_candidate_attempt_record

6. Lineage and traceability
- evaluator_lineage_map
- metadata_lineage_map
- boundary_and_source_lineage

7. Escalation rationale
- escalation_reason_code
- escalation_reason_text
- unresolved_constraints_summary

### 8.3 Escalation Determinism Requirements

Escalation metadata must be:
- complete (contains all unresolved material conflicts)
- canonical (stable shape for equivalent contexts)
- lineage-preserving
- audit-ready

## 9. Cross-Surface Invariants for This Model

1. Determinism invariant
Equivalent input context yields equivalent resolved outcome or equivalent escalate payload shape.

2. Single-terminal-outcome invariant
Each arbitration context terminates in either one resolved authoritative outcome or escalate.

3. No-new-surface invariant
The model introduces no new evaluator category or evaluator family.

4. Pre-behavioural-resolution invariant
Suppressed and ambiguous states are resolved or escalated before behavioural matrix execution.

5. Lineage-preservation invariant
All suppression, ambiguity, fallback, dominant, and escalation decisions preserve evaluator and metadata lineage.

6. Normalisation-first invariant
Metadata and provider/persona/node normalisation occur before final arbitration decisioning.

## 10. Alignment Statement

This conceptual model is aligned with:
- X.8.6 Day-0 DECOR structural intent and invariants
- X.8.6 DECOR Update 01 normalisation and propagation constraints
- X.8.6 preamble and preamble interpretation boundaries
- Method B technical-grounding requirement to reflect surfaced ingress truths

It intentionally excludes precedence ordering-rule formalisation, which is assigned to X.8.6.4.
