# FM-M6-T1 — DECOR Model Conformance

> Informational executive summary (FM-M1). Non-authoritative; where it
> differs from an authoritative record, the record governs.

## Purpose

Close the structural gap between the Fugue DECOR model's mandatory
five-section DECOR shape (Design / Extensions / Constraints /
Opportunities / Risks — `fugue-governance/decor-model.md` §3, §9) and the
divergent tranche-DECOR template that `fugue-tranche-open` actually
emitted, which left the Risks and Opportunities lenses structurally
absent from every ECOS tranche DECOR.

## Success Criteria

- `fugue-tranche-open` v1.9 emits five-section tranche DECORs (Phase 5,
  Phase 6, artefact template, decor-model loaded per §1).
- `fugue-reconcile` v1.3 verifies five-section conformance at
  reconciliation.
- The active ECOS-F:2 DECOR carries explicit Risks and Opportunities via
  a dated, append-only decor-model §7 mutation.
- No historical or protected record modified.

## In Scope

`fugue-tranche-open` and `fugue-reconcile` skill amendments (project-local
only); ECOS-F:2 DECOR mutation (DECOR.md append + session-log entry +
working mirror); FM-M6-T1 records and lifecycle; programme registry row.

## Out of Scope

ECOS-F:2 implementation work; contract/ADR/capability work; historical
tranche DECOR retrofits; global `~/.agents/skills/` corpus; lattice
repository; FM-M6-CANDIDATE (project scope / themes future concern —
unaffected, not pursued).

## Expected Deliverables

Amended skills (v1.9 / v1.3); ECOS-F:2 DECOR mutation block; FM-M6-T1
authority, DECOR, implementation, reconciliation, closure records; state
domain and registry entries.

## Potential Follow-On Work

Optional (non-mandatory, recorded in the FM-M6-T1 DECOR Opportunities
section): a five-lens conformance sweep over ECOS-F:1 evidence
(O-OP-1); a work-item five-lens traceability audit (O-OP-2). Neither is
scheduled; each requires separate authority.

## Executive Summary

FM-M6-T1 was an independent, single-tranche methodology programme that
made the Fugue tooling enforce what the DECOR model always required:
tranche DECORs now carry all five governance lenses, reconciliation can
verify that, and the one live tranche DECOR (ECOS-F:2) was brought into
conformance by lawful dated mutation rather than retrospective rewriting.
Executed and closed in one authority pass on 2026-11-19.
