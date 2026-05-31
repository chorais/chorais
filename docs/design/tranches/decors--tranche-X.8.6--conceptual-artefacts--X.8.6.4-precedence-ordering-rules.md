# Restored from Fugue Archive

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Source: archive/fugue_docs/decors/tranche-X.8.6/conceptual-artefacts/X.8.6.4-precedence-ordering-rules.md

# X.8.6.4 Deterministic Precedence Ordering Rules

Tranche: X.8.6 (Precedence Authoritative Mode)
Grounding: Method B (technical-first)
Alignment Sources: Day-0 DECOR, DECOR Update 01, X.8.6.3 Precedence Surface Model, Preamble, Preamble Interpretation, Implementer ingress analyses (X.8.6.1, X.8.6.2)

## 1. Purpose and Boundary

This artefact defines the complete deterministic ordering rules for precedence across already-defined surfaces.

It formalises:
- total ordering across precedence surfaces
- evaluator category ordering
- evaluator severity ordering
- evaluator-result-state ordering
- metadata source and key ordering
- compatibility ordering
- security and federation ordering
- behavioural matrix ordering constraints
- escalation boundary conditions

It does not redefine surfaces, does not introduce evaluator categories, and does not include implementation detail.

## 2. Authoritative Ordering Principle

Authoritative-mode resolution is defined as deterministic lexicographic ordering over a canonical precedence vector.

For any arbitration context, resolution is based on this ordered vector:

1. Security and federation boundary class
2. Evaluator category rank
3. Evaluator severity rank
4. Evaluator-result-state rank
5. Metadata source rank
6. Metadata key rank
7. Compatibility class rank
8. Canonical lineage tie-break fields

If no unique authoritative candidate is produced after the full vector is applied, the terminal state is escalate.

## 3. Total Ordering Across Surfaces

Precedence ordering across surfaces is total and fixed as follows:

1. Security and federation surface ordering
- determines hard admissibility and boundary legality
- removes non-admissible candidates before downstream ranking

2. Evaluator surface ordering
- orders admissible evaluator signals by category, severity, and result-state rank

3. Metadata surface ordering
- resolves cross-source and cross-key metadata conflicts deterministically

4. Compatibility surface ordering
- resolves remaining candidate viability among metadata-consistent candidates

5. Behavioural matrix surface constraint ordering
- accepts only one authoritative resolved outcome
- otherwise accepts explicit escalation handoff only

This ordering is deterministic, total, and reproducible across provider/persona/node normalised inputs.

## 4. Evaluator Category Ordering

The evaluator category ordering for precedence arbitration is:

1. governance
2. security
3. precedence
4. federation
5. performance
6. diagnostic

Category ordering rules:
- this ordering applies only to admissible evaluator signals
- category ordering does not create new evaluator categories
- category ordering is used for deterministic conflict resolution, not to redefine evaluator semantics

## 5. Evaluator Severity Ordering

Severity ordering is:

1. BLOCK
2. ERROR
3. WARN
4. INFO
5. PASS/NO-ISSUE

Severity ordering rules:
- higher severity outranks lower severity within the same arbitration context
- if severity ranks differ, lower-ranked severity cannot displace higher-ranked severity
- if equal severity persists, ordering continues to result-state and downstream ranks

## 6. Evaluator-Result-State Ordering

Result-state ordering for candidate resolution is:

1. dominant
2. fallback
3. suppressed
4. ambiguous

Escalate is a terminal unresolved boundary state and is not a candidate-ranking state.

Result-state rules:
- dominant outranks fallback, suppressed, and ambiguous
- fallback is eligible only when no dominant candidate remains admissible
- suppressed and ambiguous are non-authoritative for behavioural execution input
- unresolved ambiguous terminal contexts transition to escalate

## 7. Metadata Source and Key Ordering

Metadata ordering applies after admissibility and evaluator ordering have established the active candidate set.

### 7.1 Metadata Source Ordering

Source ordering is:

1. security metadata
2. federation metadata
3. compatibility metadata
4. governance metadata
5. evaluator operational metadata
6. lifecycle metadata
7. provenance metadata
8. diagnostic metadata

Source ordering rules:
- higher-ranked source wins source-level collisions when semantic scope overlaps
- implicit overrides between security, federation, and compatibility must be made explicit before final selection
- collision outcomes must preserve full lineage and conflict traces

### 7.2 Metadata Key Ordering

Within a given source, key classes are ordered as:

1. hard-boundary keys
2. trust and locality keys
3. compatibility-viability keys
4. governance-policy keys
5. lifecycle-state keys
6. provenance keys
7. diagnostic-context keys

Key ordering rules:
- if source rank is equal, higher key class rank wins
- if both source and key-class ranks are equal and values materially conflict, tie transitions to canonical lineage tie-break
- if canonical tie-break cannot produce uniqueness, escalate

## 8. Compatibility Ordering

Compatibility class ordering is:

1. incompatible
2. conditionally-compatible
3. compatible

Compatibility ordering rules:
- incompatible outranks all non-incompatible compatibility classes for blocking authority
- conditionally-compatible outranks compatible where explicit constraints remain active
- compatibility ordering is applied only after security/federation admissibility and metadata ordering
- unresolved conflicts among equally ranked compatibility outcomes transition to escalate

## 9. Security and Federation Ordering

Security and federation ordering defines admissibility precedence for distributed and trust-boundary contexts.

### 9.1 Security/Federation Boundary Classes

Boundary class ordering is:

1. security hard deny
2. federation hard deny
3. security constrained allow
4. federation constrained allow
5. unconstrained allow

Boundary class rules:
- hard deny classes suppress candidate admissibility before evaluator-category ranking
- constrained allow remains admissible but carries constraint weight into metadata and compatibility phases
- if boundary-class conflicts remain irreducible after normalisation, escalate

### 9.2 Security/Federation Conflict Resolution

Conflict resolution rules:
- security/federation conflicts must be made explicit through override normalisation
- irreducible trust-boundary conflicts escalate
- irreducible workspace-boundary conflicts escalate
- irreducible locality requirement conflicts escalate

## 10. Behavioural Matrix Ordering Constraints

Behavioural matrix ordering constraints are:

1. precedence must complete before behavioural matrix evaluation begins
2. behavioural matrix receives exactly one of:
- a single authoritative resolved outcome
- an explicit escalation handoff descriptor
3. suppressed and ambiguous outputs are non-admissible behavioural matrix execution inputs
4. behavioural matrix cannot disambiguate precedence conflicts

## 11. Canonical Tie-Break Ordering

If all prior ranks are equal, deterministic tie-break ordering is applied in this fixed order:

1. evaluator lineage identity
2. metadata lineage identity
3. provider/persona/node canonical lineage identity
4. deterministic canonical candidate identity

If tie-break ordering cannot yield a unique candidate, escalation is mandatory.

## 12. Escalation Boundary Conditions

Escalation is the only permitted unresolved terminal state.

Escalation boundary conditions are met when any of the following remains unresolved after full ordering application:

1. no admissible candidate remains after security/federation boundary ordering
2. multiple candidates remain equally ranked after category, severity, and result-state ordering
3. metadata source/key conflicts remain materially irreducible
4. compatibility conflicts remain materially irreducible
5. provider/persona/node divergence remains non-normalisable into a unique candidate
6. ambiguous state cannot be deterministically reduced to a unique authoritative candidate

Escalation output must preserve the structured escalation metadata model defined in X.8.6.3 and required by DECOR Update 01.

## 13. Determinism and Governance Invariants

This ordering model enforces:

1. determinism invariant
- same normalised inputs produce same resolved output or same escalation class

2. total-ordering invariant
- all arbitration contexts map to a unique ordered outcome or escalate

3. strict-authoritative-mode invariant
- no multi-authoritative terminal outcomes

4. no-new-surface/no-new-category invariant
- existing surfaces and evaluator categories only

5. propagation-boundary invariant
- suppressed and ambiguous states never enter behavioural matrix execution as authoritative inputs

## 14. Alignment Statement

This artefact is DECOR-aligned and Method B-grounded.

It is consistent with:
- X.8.6 Day-0 DECOR invariants (determinism, total ordering, strict authoritative mode, escalation boundary)
- X.8.6 DECOR Update 01 requirements (provider ordering normalisation, metadata normalisation, override normalisation, suppressed/ambiguous propagation constraints, structured escalation metadata)
- X.8.6.3 Precedence Surface Model boundaries and semantics
- X.8.6 ingress analyses as surfaced technical truths for conflict classes and divergence patterns
