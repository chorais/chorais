# DEMO-ALIGNMENT — Tranche Map (Operational)

**Programme:** DEMO-ALIGNMENT · OPEN
**Derived from:** `programme-map.md` (expected tranche topology)
**Updated:** 2026-11-24 (DEMO-AL:5 OPENED + AL5-WP1 commissioned — combined act
AD-AL3-CLOSE-01 + AD-DEMO-AL5-OPEN-01; AL:3 closure package recorded at
`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/`).
Prior update 2026-11-24 (DEMO-AL:3 CLOSED — authority AD-AL3-WP3-REVIEW-01; AL:4 row
backfilled per recorded AD-AL4-CLOSE-01).
Prior update 2026-11-23 (programme-open; identifiers migrated to canonical `DEMO-AL:X` per

AD-DA-03 — former `DEMO-ALIGNMENT:X` notation retained as historical provenance).

---

| Tranche | Name | Mandate (anticipated) | Exit condition | Status | CAND-0146 phase mapping |
|---|---|---|---|---|---|
| DEMO-AL:1 | Surface Alignment | Single operator origin; sutarti consolidation; Presence serving; chorais-web retirement; fabrication removal on the consolidated surface; authentication alignment | One operator origin only | [x] CLOSED 2026-11-24 (authority AD-DEMO-AL1-CLOSURE-01); closure record + preserved state evidence: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/` (incl. `state/`); session-log §1–§44 | P1 auth plane · P2 security policy module · P3 RBAC unification · P6 burn-in · P7 retirement (P5 not-ported rule applied at port time) |
| DEMO-AL:2 | Narrative Alignment | Audit every demo beat/showcase/storyline/assertion: prove · show · explain · defer · remove | Every beat dispositioned | [x] CLOSED 2026-11-24 (authority AD-DEMO-AL2-CLOSURE-01); closure record + preserved state evidence: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-2/` (incl. `state/`); session-log §1–§13; register 70/70 beats dispositioned; successor inputs + draft AL:4 charter recorded; next authority event DPI-WP-1-COMMISSION-01 | — |
| DEMO-AL:3 | Runtime Alignment | All demonstrated capabilities execute real runtime pathways; no mocked/surrogate routes (Chord execution, governance evidence, provider execution, memory writes, trace receipts) | Pathway audit clean | [x] CLOSED 2026-11-24 (authority AD-AL3-WP3-REVIEW-01); records: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/` (session-log §1–§9) + authority domain (AD-DEMO-AL3-OPEN-01 → AD-AL3-WP1-REVIEW-01 → AD-AL3-WP2-REVIEW-01 → AD-AL3-SCCD-01 → AD-AL3-WP3-REVIEW-01) + completion bundle `tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-3/`; WP-1 Runtime Discovery COMPLETE · WP-2 Runtime Alignment Corrections ACCEPTED/CLOSED · WP-3 Capability Completion ACCEPTED/CLOSED; Finding E CLOSED | P5 residual real-data work (story timeline derivation) executed/absorbed via WP-1 inventory; narrative corrections executed in WP-2 |
| DEMO-AL:4 | Capability Alignment | Recover orphaned demonstration-relevant capability (mesh, lattice telemetry, runtime metrics, chaos, fabric visualisation) — only where demonstrable | Recovered capabilities demonstrable or dispositioned | [x] CLOSED 2026-11-24 (authority AD-AL4-CLOSE-01; row backfilled 2026-11-24); recovery register: Telemetry RECOVERED (AL4-WP-1) · Fabric Surface RECOVERED (AL4-WP-4) · Performance Evidence RECOVERED (AL4-WP-5) · Mesh Authority RATIFIED (SutartiRuntime, AD-AL4-WP2-REVIEW-01 R-3) · Archived Mesh Estate DISPOSITIONED (RECOVER-AS-IS = 0) · Distributed Estate NOT RECOVERED · Chaos/Stress → DX future concerns DX-FC-CHAOS-01 / DX-FC-STRESS-01; predecessor DPI-WP-1 CLOSED (AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01) | P4 wiring executed as AL4-WP-1/-4/-5; chaos/stress preconditions unresolved → future concerns, not recovery debt |
| DEMO-AL:5 | Demonstration Validation | Validate Narrative/Demonstration/Runtime-Reality alignment under operator-led execution — "Can we prove it? Can we demonstrate it? Can we trust it?" | Rehearsal + defensibility PASS | [ ] OPEN 2026-11-24 (combined act AD-AL3-CLOSE-01 + AD-DEMO-AL5-OPEN-01 Part II; tranche active upon issue; no fugue-tranche-open lifecycle run — FM-M7 compression); AL5-WP1 Demonstration Validation commissioned and OPEN (Part III: Streams A–E; SC-1..SC-5; AC-1..AC-8; rules DA-P1 + AL3-P6/P7/P12/P13); validation entry inventory = AL:3 runtime-alignment baseline (SI-1); next authority event AL5-WP1 Demonstration Validation Review | — |
| Closure | — | Programme determination CC-1…CC-7; successor decision (authority-reserved) | CC-1…CC-7 evaluated | — | — |

## Notes

- CAND-0146 spans DEMO-AL:1 / :3 / :4 by phase; the ADR itself is the architectural decision for
  the whole consolidation and is not re-scoped by the tranche split.
- **AD-DA-01 (2026-11-23):** pre-promotion execution authority for CAND-0146 work packages in
  DEMO-AL:1 — implementation/validation/integration/burn-in/evidence authorised ahead of ADR
  promotion; promotion itself remains an external authority act. Discharged on formal promotion
  or DEMO-AL:1 closure, whichever first. The former opening precondition ("CAND-0146 disposition
  resolved before DEMO-AL:1") is satisfied by this determination.
- **AD-DA-02 (2026-11-23):** baseline frozen (ALPHA-DEMO closure + programme-open state);
  work-package admission per the six permitted categories; priority order Truthfulness >
  Governance > Evidence > Readiness > Convenience.
- Tranche-opening preconditions: run `fugue-tranche-open` per tranche; scope admission rule
  (charter §Programme Intent) and AD-DA-02 admission rule apply at each opening ruling.
- This map is operational and may evolve during execution; the programme map records the
  authoritative topology frame.

*End of tranche map.*
