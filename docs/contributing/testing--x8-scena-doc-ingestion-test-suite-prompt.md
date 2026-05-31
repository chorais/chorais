# Restored from Fugue Archive

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Source: archive/fugue_docs/testing/x8-scena-doc-ingestion-test-suite-prompt.md

# X.8 Scena Documentation Ingestion Test Suite Prompt
Version: X.8.1.L
Scope: Documentation stability and regeneration checks for scena architecture/spec docs

## Prompt (copy into GC)
You are validating documentation ingestion stability for the X.8 scena tranche.

Target documents:
- docs/diagrams/x8-scena-registry-storage-architecture-diagram.md
- docs/adr/0059-scena-retention-policy-specification.md
- docs/specs/runtime/scena-creation-ingestion-materialization-spec.md

Authoritative lifecycle source:
- docs/adr/0058-scena-lifecycle-contract.md

### Objectives
1. Confirm all three target docs are parseable and structurally complete.
2. Confirm each target doc references ADR-0058 for lifecycle semantics.
3. Confirm none of the target docs restates lifecycle states/transitions as authoritative definitions.
4. Confirm canonical registry terminology is present and consistent:
- RegistryEntry
- metadata_extensions
- capabilities_contract
- governance/security/precedence/federation metadata domains
5. Confirm diagnostic integration points are present and use X7Cxx or X76xx domain references.
6. Confirm deterministic and replay-safe language is present and not contradicted.
7. Confirm diagrams/pseudocode/table sections required by tranche docs are present.

### Validation Steps
A. Existence and section checks
- Verify all target files exist.
- Verify each has a title, version/status headers, and reference section.

B. ADR-0058 compliance checks
- Verify each target doc contains explicit ADR-0058 reference text.
- Fail if any target doc defines lifecycle states or transitions as new source-of-truth.

C. Terminology checks
- Verify each target doc uses canonical terms:
  - RegistryEntry
  - metadata_extensions
  - capabilities_contract
- Verify ingestion pipeline wording includes parse -> validate -> construct -> attach metadata -> register -> materialize.

D. Diagnostic checks
- Verify each target doc contains diagnostic domain guidance (X7Cxx or X76xx).
- Verify at least one explicit diagnostic integration point appears in each target doc.

E. Determinism/replay checks
- Verify each target doc mentions deterministic and replay-safe expectations.
- Fail if wording suggests non-deterministic ingestion behavior.

F. Document-specific checks
1) Diagram doc:
- Must include ScenaRegistry HOT tier, WARM tier, COLD tier.
- Must include promotion and archival/dematerialization flows.
- Must show evaluator interactions (governance/security/precedence/replay sealing).
- Must distinguish RegistryEntry ownership vs serialized record ownership.

2) Retention ADR companion:
- Must define retention policy configuration model.
- Must define default retention windows for ACTIVE/GREEN_END/FAILED/ARCHIVED.
- Must define workspace overrides and governance-visible retention metadata.
- Must define retention diagnostics and interaction with replay/governance/security/precedence/federation.

3) Creation/Ingestion/Materialization spec:
- Must include flow diagram.
- Must include canonical ingestion pseudocode.
- Must include materialization policy table.
- Must reference ADR-0058 for lifecycle semantics instead of redefining them.

### Output format
Return a single report with:
1. PASS/FAIL per document
2. Requirement matrix (requirement -> status -> evidence line snippets)
3. Drift findings (if any)
4. Minimal patch recommendations (if any)
5. Final verdict:
- PASS: all requirements satisfied
- FAIL: list blocking requirements

### Hard failure rules
Return FAIL immediately if any condition is true:
- Missing target document
- Missing ADR-0058 reference in any target document
- Any target document redefines lifecycle semantics as authoritative
- Missing canonical terminology across all target docs
- Missing diagnostics domain references

### Suggested implementation style
- Use deterministic string/regex checks first.
- Use semantic checks second for context-sensitive violations.
- Keep findings concise and evidence-backed.

## Optional Local Runner Outline
If implementing as automated tests:
- Create a single test module under tests/unit/ (for example: test_docs_scena_ingestion_stability_x81l.py)
- Use file reads + regex checks + semantic assertions.
- Emit assertion messages that include file path and missing requirement.
