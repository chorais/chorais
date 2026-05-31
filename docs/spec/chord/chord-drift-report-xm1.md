# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-drift-report-xm1.md.

# Chord Grammar/AST/IR/Scena Drift Report
Version: X.M.3
Status: Final

## Scope
X.M.1 baseline drift analysis across:
- `spec/chord.ebnf`
- `spec/chord-ebnf.txt`
- `chord/grammar/Chord.g4`
- `chord/parser/ast.py`
- `chord/ir/builder.py`
- `chord/ir/effective_builder.py`
- canonical ingestion and runtime golden tests

X.M.3 semantic extension analysis across:
- `chorais/scena/ast.py`
- `chorais/scena/validation/*`
- `chorais/scena/expansion/*`
- `chorais/scena/canonicalisation/*`
- `chorais/runtime/context_builder.py`

## Confirmed Drift Items
1. Legacy EBNF drift (`spec/chord-ebnf.txt`)
- Finding: legacy file does not represent current top-level declaration set and governance/profile/posture surface.
- Impact: documentation ambiguity and freeze risk.
- Classification: non-syntax documentation drift.
- Status: REQUIRED to de-authorize in X.M.1 (done via freeze docs).

2. Spec docs were stubs
- Finding: core spec pages under `fugue_docs/specs/chord/` were draft stubs and lacked frozen contract detail.
- Impact: contract not auditable end-to-end.
- Classification: non-syntax documentation drift.
- Status: REQUIRED and completed in X.M.1.

3. Interpolation description drift potential
- Finding: interpolation semantics are implemented through parser/IR processing on string/heredoc content paths; this can be misread as dedicated grammar-level interpolation forms.
- Impact: implementers can over-assume parse-tree constructs.
- Classification: semantics-doc drift.
- Status: REQUIRED clarification added in freeze docs.

## No-Drift Confirmations
- `spec/chord.ebnf` and `chord/grammar/Chord.g4` align on current top-level declaration family.
- Parser visitor coverage exists for expansion/profile/posture/assembly/scena stage governance surfaces.
- File IR and effective IR contain matching governance/profile/posture conversion pathways.
- Golden ingestion/runtime suites enforce deterministic outputs for fixture corpus.

## Required Changes List (X.M.1)
Completed required changes:
1. Freeze and publish language contract docs.
2. Freeze EBNF authority and de-authorize legacy EBNF text artifact.
3. Publish explicit drift report and approval gate.
4. Publish golden/dark syntax test plan and documentation alignment plan.

Deferred non-syntax hardening recommendations:
1. Improve parser diagnostics line/column detail where recovery fallback currently obscures source position.
2. Expand dark tests around malformed stage governance annotations and graph directive ambiguity.

## Approval Gate
Syntax/grammar changes proposed in X.M.1: none.

Gate decision:
- No grammar or syntax mutation performed in X.M.1 freeze.
- No approval hold required for this tranche.

Future gate rule:
- Any future change to grammar tokens, productions, or AST shape must be listed here first and explicitly approved before implementation.

## X.M.3 Addendum
Canonical X.M.3 semantic drift report is published at:
- `fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md`

X.M.3 gate result:
- No IR/scena/runtime shape drift requiring code changes.
- Documentation drift resolved by frozen semantic contract artifacts.


---
Archival remainder: archive/fugue_docs/specs/chord/chord-drift-report-xm1.md
