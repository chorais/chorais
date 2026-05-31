# Durable Extraction

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Extracted from archive/fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md.

# Chord Documentation Publication Drift Report
Version: X.M.6
Status: Final

## Scope
Documentation alignment across the frozen Chord, runtime, and Chorais reference set published in X.M.1 through X.M.5, plus the new X.M.6 publication bundle.

## Confirmed Drift Items
1. Historical alignment plan remained active
- Finding: the X.M.1 documentation alignment plan still read as an active plan rather than a historical reference.
- Impact: readers could mistake superseded guidance for a live publication workflow.
- Status: superseded by the X.M.6 publication bundle.

2. Publication index was missing
- Finding: there was no single navigation page tying together the frozen X.M.1-X.M.5 docs set.
- Impact: the published corpus was harder to audit and traverse.
- Status: resolved by the X.M.6 publication bundle.

3. Chorais reference pages were draft stubs
- Finding: the registry schema and introspection surfaces pages still contained draft-stub TODO content.
- Impact: the broader documentation set did not read as fully published.
- Status: normalized into final reference docs.

4. Cross-link gaps in frozen pages
- Finding: the key Chord and runtime reference pages did not point at the publication bundle or the tranche-level drift report.
- Impact: follow-on readers had no clear entry point into the consolidated document set.
- Status: updated.

## No-Drift Confirmations
- No grammar, parser, IR, scena, runtime, or CLI semantics changed in X.M.6.
- Frozen contract pages remain authoritative for their original tranche boundaries.
- The new publication bundle is a documentation index only and does not introduce new runtime behavior.

## Required Changes List (X.M.6)
Completed required changes:
1. Publish a central documentation bundle for X.M.1-X.M.5.
2. Normalize the remaining Chorais reference pages.
3. Add publication cross-links from the frozen docs.
4. Supersede the X.M.1 alignment plan with the X.M.6 publication bundle.

## Approval Gate
- No syntax, IR, scena, runtime, or CLI behavior was changed.
- No approval hold required.


---
Archival remainder: archive/fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md
