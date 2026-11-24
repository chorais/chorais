# DEMO-ALIGNMENT — Programme-Open Report

**Created:** 2026-11-23 (programme-open Phases 1–11)
**Disposition:** PROGRAMME OPEN APPROVED · ARTEFACT GENERATION AUTHORISED
(Authority act: `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md`, verbatim)

---

## Evidence Sources

- `.fugue/history/ALPHA-DEMO/` — programme map, debt register, closure authority records
  (ALPHA-D1/D3, Programme Closure Act, Programme Success Assessment).
- `.fugue/state/programme-close-report-ALPHA-DEMO.md` — closure outcome, successor information,
  remaining routed debt headline.
- `.fugue/fugue-config.yaml`, `.fugue/codebase-guide.md`, `.fugue/repository-map.md` — repository
  conventions, protected areas, federated-platform model.
- `docs/adr/0081-cli-boundary-split.md` — boundary clause under amendment (line 47).
- `.fugue/work/adr-candidates/CAND-0146-*` — consolidation candidate + analysis sidecar
  (file:line evidence at the 2026-11-23 baseline).
- Authority guidance (2026-11-23) — recorded verbatim as the chartering authority act.

## Inherited Discoveries

- ALPHA-DEMO CLOSED · COMPLETE · SUCCESS; no successor commissioned; future work = independent
  follow-on — DEMO-ALIGNMENT is commissioned within the recorded "Demonstration Validation and
  External Delivery" candidate domain.
- Deferred debt A2/A3/A4 with unchanged external destinations — carried by reference, not absorbed.
- Standing constraints §B carried unlifted (ADR-RX-01, ECOS-F pauses ×13, XM8 freeze, DP-7,
  O-R10, sentinels, protected areas, AP-6 additive discipline).
- Surface investigation findings seeded into debt register §C (C1–C12) across the six mandated
  categories, including three Truthfulness Violations (C1, C2, C6).

## Interview Summary

Conducted via the authority's written guidance; identity, purpose, outcomes (incl. Provenance
Integrity), constraints, successor expectation, and all four amendments (DA-P1, CC-7,
five-tranche topology, six-category debt taxonomy) captured in the charter, completion model,
and tranche map.

## Completion Model (summary)

Objective: prove demonstrated capability is truthful, coherent, governable, externally
defensible — the demonstration no longer depends on explanation.
Outcomes O-1…O-6 · Acceptance criteria AC-1…AC-7 · Completion conditions CC-1…CC-7, all
UNSATISFIED at open. CC-7 requires independent-observer review; not satisfiable by
self-assessment.

## Generated Artefacts

| Artefact | Location |
|---|---|
| Authority act (verbatim) | `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md` |
| Programme charter | `.fugue/history/DEMO-ALIGNMENT/programme-charter.md` |
| Completion model | `.fugue/history/DEMO-ALIGNMENT/programme-completion-model.md` |
| Debt register | `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` |
| Programme map | `.fugue/history/DEMO-ALIGNMENT/programme-map.md` |
| Programme inputs (discovery) | `.fugue/state/DEMO-ALIGNMENT/programme-inputs.md` |
| Tranche map (operational) | `.fugue/state/DEMO-ALIGNMENT/tranche-map.md` |
| Open report (this file) | `.fugue/state/DEMO-ALIGNMENT/programme-open-report.md` |

Additionally: CAND-0146 provenance amended at open — `Origin` re-housed from `strategic-work` to
`DEMO-ALIGNMENT`, revision appended to its provenance block (candidate number unchanged).

## Key Programme Success Statement (recorded per authority guidance)

> DEMO-ALIGNMENT succeeds when the demonstration no longer depends on explanation.
>
> All displayed information is truthful.
> All demonstrated capabilities are real.
> All narrative claims are supported by evidence.
> All unresolved weaknesses are explicitly dispositioned.
> The platform presented to an external audience is the platform that actually exists.

## Alignment Verification (authority question)

The authority asked whether the guidance aligns with the previously discussed chorais-web/sutarti
consolidation. Finding: **aligned, with two refinements.**

1. Tranche separation refines CAND-0146's phase boundaries: P4 (orphaned wiring) moves from :1
   to :4 "only where demonstrable"; P5 residuals move to :3 "no mocked routes". The ADR remains
   the architectural decision for the whole staged consolidation — not re-scoped, only re-housed.
2. DA-P1 formalises what was implicit: AP-1 was the driver for choosing consolidation over
   proxying (fabricated routes mounted on the authenticated surface were the core defect);
   DA-P1 elevates it to governing principle.

No tension found between the guidance and CAND-0146's decision content.

## Confidence Assessment

**HIGH.** Basis: the programme is commissioned inside a recorded successor frame (not invented);
all inherited items carry verifiable citations; the completion model was defined at open per
authority amendments; artefacts are internally consistent (charter ↔ completion model ↔ register
↔ map ↔ tranche map).

## Uncertainties

- ~~CAND-0146 disposition remains an external authority act — :1 execution of P1+ presumes
  promotion or an explicit authority ruling to execute pre-promotion.~~ **Resolved by AD-DA-01**
  (pre-promotion execution authorised for DEMO-AL:1; promotion still required for architectural
  ratification and for AC-2 at programme determination).
- Tranche :4 fabric-visualisation scope must not imply commissioning Lattice DF-B/DF-C
  (B8 unlifted).
- Narrative artefacts for :2 (playbook, runbook) live partly outside this repository; :2 opening
  should locate and reference them explicitly.
- Suite-green (A2 lineage) constrains :5 rehearsal builds; demo baseline pinning discipline
  inherited from ALPHA-DEMO applies.

## Authority Determinations Recorded Post-Open (2026-11-23)

| ID | Effect |
|---|---|
| AD-DA-01 | Pre-promotion execution authority for CAND-0146 work packages in DEMO-AL:1 — implementation/validation/integration/burn-in/evidence authorised; ADR promotion remains unauthorised by this act; discharged on promotion or DEMO-AL:1 closure. The opening precondition noted above is satisfied. |
| AD-DA-02 | Baseline frozen (ALPHA-DEMO closure + programme-open state); six-category admission rule; excluded categories default-deny; priority Truthfulness > Governance > Evidence > Readiness > Convenience. |
| AD-DA-03 | Canonical tranche identifiers `DEMO-AL:1…N`; programme artefacts amended (map, tranche map, completion model, debt register, this report); former notation retained as historical provenance. |

Verbatim records: `AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md`,
`AUTHORITY-AD-DA-02-BASELINE-FREEZE.md`, `AUTHORITY-AD-DA-03-CANONICAL-TRANCHE-IDS.md`
(history root).

## Next Recommended Action

Open **DEMO-AL:1 Surface Alignment** (formerly DEMO-ALIGNMENT:1) via `fugue-tranche-open`. The
CAND-0146 precondition is resolved by AD-DA-01; remaining preconditions are operational
(sutarti/presence processes, demo baseline pin per AD-DA-02).

---

*End of programme-open report.*
