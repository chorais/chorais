# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md.

# Chord IR/Scena Drift Report
Version: X.M.3
Status: Final

## Scope
Drift analysis across:
- AST to IR builder
- IR to effective IR builder
- effective IR to ScenaAST
- scena validation/expansion/canonicalisation engines
- runtime lowering surfaces
- semantic docs and semantic tests

## Confirmed Mismatch Review
1. AST <-> IR
- Result: no shape mismatch found in frozen declaration families.
- Notes: scena stage graph normalization is strict and deterministic.

2. IR <-> Effective IR
- Result: no shape mismatch found.
- Notes: effective layer intentionally deep-copies and canonical-orders several maps/lists.

3. Effective IR <-> ScenaAST
- Result: no shape mismatch found.
- Notes: stage name uniqueness and transition target existence are enforced at conversion.

4. ScenaAST <-> Canonicalisation
- Result: no shape mismatch found.
- Notes: pass order and ordering policy are deterministic and fixed.

5. Scena <-> Runtime
- Result: no shape mismatch found for runtime context projection.
- Notes: deterministic registry extraction and initial-stage resolution validated by tests.

6. Spec <-> Implementation
- Result: X.M.1/X.M.2 docs lacked complete semantic-contract granularity for IR/scena/lowering.
- Classification: documentation drift.

7. Spec <-> Tests
- Result: semantic behavior is covered by unit + golden suites; plan documentation required expansion.
- Classification: documentation/test-plan drift.

## Required Changes List (X.M.3)
Required in this tranche:
1. Publish frozen IR semantic contract.
2. Publish frozen Scena semantic contract.
3. Publish frozen lowering contract.
4. Publish frozen governance/metadata contract.
5. Update existing chord spec docs to include X.M.3 semantic freeze details.
6. Publish semantic golden/dark test plan.

Required code changes in X.M.3:
- none.

Deferred (non-required) observations:
- none blocking for X.M.3 freeze.

## Approval Gate
IR or Scena shape changes proposed: none.

Gate decision:
- No IR/scena dataclass or runtime shape mutation performed in X.M.3.
- No approval hold required.

Future gate rule:
- Any IR/scena shape change must be documented here, marked REQUIRED, and explicitly approved before implementation.


---
Archival remainder: archive/fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md
