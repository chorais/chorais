# ALPHA-DEMO:1 — Opening Readiness Review and Demonstration Gap Assessment

> Informational and non-authoritative (FM-M1). The authoritative records of this
> tranche remain the session log, DECOR, and authority records in this directory.

## Purpose

Establish, with evidence, the shortest achievable route from the committed ECOS baseline to a compelling developer, operator and end-user demonstration of Chorais — before any ALPHA-DEMO:2 implementation work is commissioned. :1 is a read-only review tranche: it assesses readiness, it does not build.

## Success Criteria

- A gap-assessment matrix covering AD-SC-1…12, classified per the binding N-R1 matrix (Exists / Wiring Gap / Controlled Implementation / Deferred), independently for Perspective A (Developer), B (Operator), C (End User), every cell evidence-cited against the committed AP-6 baseline.
- A **Perspective C Critical Path** documenting the minimum user-facing experience, required implementation effort, dependencies, blockers, and estimated tranche placement — formally evidencing whether AD-SC-12 is the dominant source of new §6 implementation work.
- A memorability analysis answering: *if an informed observer watched a 15-minute live Chorais demonstration today, what would they remember 24 hours later?* — separately per perspective, driving :2+ prioritisation.
- Dispositioned ALPHA-DEMO debt-register §A rows (A1 already dispositioned by Directive ALPHA-D1).
- An AP-1-verified demonstration scenario shortlist.
- A readiness verdict for commissioning ALPHA-DEMO:2.

## In Scope

Assessment and classification of existing capability across all six implementation roots (`chorais/`, `chord/`, `cognition/`, `sutarti/`, `ensemble/`, `presence/`) and Lattice, strictly against the committed baseline (chorais `bb596dbe`, lattice `a48b2e4`); debt disposition; scenario selection; :2 commissioning recommendation.

## Out of Scope

Any implementation, integration, or visualisation work; modification of `docs/adr/`, `docs/design/`, `docs/architecture/`; standing-pause lifts; satisfaction of AD-SC-1…12 themselves; ECOS-G/H/I, GOV, DX, or RC work.

## Expected Deliverables

1. N-R1 classification matrix (AD-SC-1…12 × perspectives A/B/C).
2. Perspective C Critical Path.
3. Memorability analysis (three perspectives).
4. Debt §A disposition record.
5. Demonstration scenario shortlist.
6. ALPHA-DEMO:2 commissioning recommendation.

## Potential Follow-On Work

- ALPHA-DEMO:2 commissioning — topology determined by the :1 gap assessment; the matrix and Perspective C Critical Path are authority inputs into that planning (N-R1).
- Likely §6 controlled-implementation candidates (to be evidenced, not assumed): Presence live-endpoint wiring, a real-LLM provider path through the certified cluster route, a `lattice persist` command, and a minimal end-user interface.

## Executive Summary

ALPHA-DEMO:1 is the demonstration-readiness gate of the ALPHA-DEMO programme: a read-only, evidence-led gap assessment that classifies every planned success criterion (AD-SC-1…12) from three observer perspectives against the committed ECOS baseline, produces the critical path for the one known gap with no substrate (the end-user experience, AD-SC-12), identifies which demonstrations create lasting observer memory, and hands the Authority a complete, evidence-cited basis for commissioning ALPHA-DEMO:2. It exists so that the programme builds only what the evidence says is missing.
