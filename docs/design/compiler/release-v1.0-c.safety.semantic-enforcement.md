# Release v1.0 C.safety.semantic-enforcement Contract

Category: Lane C Static Analysis Persona
Lane: C - Semantic Compiler and Language Definition
Tranche: C.safety.semantic-enforcement
Status: Implemented
Date: 2026-05-31

## 1. Scope

This tranche implements deterministic static semantic enforcement over IR v2 and EffectiveIR v2 only.

Primary implementation surface:
- chord/pipeline_v2/semantic_enforcement.py

Public API:
- enforce_semantic_safety(ir_v2, effective_ir_v2) -> SemanticEnforcementReportV2

## 2. Static Analysis Engine Rules

Implemented compile-time deterministic rules:
- unreachable stages
- unreachable transitions
- invalid transition targets (goto/when/on_error)
- invalid invocation kinds and signatures
- invalid argument types (non JSON-like deterministic values)
- invalid scena operational block surfaces in IR metadata
- invalid scena -> chorus binding (run target shape and mismatch)
- invalid metadata usage (missing schema and non-map metadata)
- invalid governance/compatibility overlap semantics
- invalid persona/capability surfaces
- invalid uses/assembly-expansion surface kinds

## 3. Determinism Enforcement

Enforced determinism surfaces include:
- canonical stage ordering
- canonical invocation ordering
- canonical transition ordering
- canonical metadata map key ordering
- deterministic transition semantics (duplicate goto/on_error/when conflict checks)
- deterministic capability routing surfaces (sorted unique provider candidates)
- deterministic distributed lineage vector ordering
- deterministic diagnostic ordering and report digest

## 4. Distributed Safety Enforcement

Enforced distributed safety surfaces include:
- distributed metadata key completeness
- cross-node IR -> EffectiveIR stage-id preservation
- cross-node run-target preservation
- allow/deny safety conflict detection
- ingress safety scalar constraints
- distributed lineage determinism checks

## 5. Persona/Capability Enforcement

Compile-time persona/capability enforcement includes:
- required persona_id/policy_version/scope
- required capability_id for invocation-bearing graphs
- required provider_candidates for invocation-bearing graphs
- deterministic persona alias-surface ordering checks when present

## 6. Diagnostic Surfaces

Diagnostics are deterministic and machine-readable:
- schema: SemanticDiagnosticV2
  - code
  - family
  - severity
  - surface
  - path
  - message
  - metadata
- report schema: SemanticEnforcementReportV2
  - diagnostics (deterministically sorted)
  - grouped (family-keyed deterministic tuples)
  - summary (counts + deterministic digest)

Diagnostic families:
- E-CSAF-STAGE
- E-CSAF-TRANSITION
- E-CSAF-INVOCATION
- E-CSAF-ARGUMENT
- E-CSAF-SCENA-BLOCK
- E-CSAF-RUN-BINDING
- E-CSAF-METADATA
- E-CSAF-ASSEMBLY-EXPANSION
- E-CSAF-PERSONA
- E-CSAF-CAPABILITY
- E-CSAF-DET
- E-CSAF-DIST

## 7. Contract Alignment

Alignment with authoritative contracts:
- syntax authority remains spec/chord.ebnf (unchanged)
- semantic authority remains C.language.contract-definition
- lowering/projection authority remains C.compiler.contract-alignment

This tranche does not modify:
- parser/AST generation logic
- lowering/projection logic
- runtime/evaluator/provider execution logic

## 8. Verification

Targeted validation suites:
- tests/unit/test_semantic_enforcement_csafety.py
- tests/unit/test_compiler_pipeline_v2_b24.py

Combined targeted result at tranche completion:
- 27 passed

## 9. Published Artifacts

Code:
- chord/pipeline_v2/semantic_enforcement.py
- chord/pipeline_v2/__init__.py

Tests:
- tests/unit/test_semantic_enforcement_csafety.py

Governance/docs:
- docs/design/compiler/release-v1.0-c.safety.semantic-enforcement.md
- docs/audit/release-v1.0-lane-c-sidas.md (Section 21.3)
- docs/design/tranches/release-v1.0-path-c-overview.md
