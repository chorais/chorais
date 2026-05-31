# Chord Documentation Alignment Plan

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.1
Status: Superseded

## Goal
Keep language documentation synchronized with executable grammar, parser behavior, and effective IR semantics after X.M.1 freeze.

## Authoritative Document Set
- `fugue_docs/specs/chord/chord-language-spec.md`
- `fugue_docs/specs/chord/chord-ebnf-frozen.md`
- `fugue_docs/specs/chord/chord-governance-blocks.md`
- `fugue_docs/specs/chord/chord-profiles-and-postures.md`
- `fugue_docs/specs/chord/chord-effective-ir.md`
- `fugue_docs/specs/chord/chord-default-profile-injection.md`
- `fugue_docs/specs/chord/chord-drift-report-xm1.md`
- `fugue_docs/specs/chord/chord-syntax-golden-dark-test-plan-xm1.md`

## Sync Rules
1. Grammar-first changes
- If `chord/grammar/Chord.g4` changes, update `spec/chord.ebnf` and refresh affected freeze docs in the same tranche.

2. AST/IR semantic changes
- If parser mapping or effective merge behavior changes, update:
  - language spec
  - governance/profile/posture docs
  - drift report required changes section

3. Golden evidence
- Every semantic contract change must include updated or added golden fixtures and deterministic assertions.

## Ownership and Review
- Primary owner: language/runtime maintainers.
- Required reviewers: grammar owner plus runtime-governance owner.

## Completion Criteria for Follow-On Tranches
- No draft stubs in chord spec folder.
- Drift report reflects latest known divergence points.
- Golden/dark test plan maps to implemented tests.
- Approval gate section updated before any syntax mutation.

## Supersession
This X.M.1 alignment plan is superseded by the X.M.6 publication bundle:
- `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`
