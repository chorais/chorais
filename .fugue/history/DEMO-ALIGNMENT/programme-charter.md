# DEMO-ALIGNMENT — Programme Charter

**Programme:** DEMO-ALIGNMENT
**Name:** Demonstration Alignment Programme
**Type:** Demonstration Readiness, Truthfulness, Narrative Alignment, Operational Coherence
**Status:** OPEN (opened 2026-11-23)
**Chartering authority act:** `AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md` (verbatim, 2026-11-23)

---

## Why This Programme Exists

ALPHA-DEMO proved capability (Programme Success Assessment 2026-11-23: COMPLETE · SUCCESS).
DEMO-ALIGNMENT shall prove that the demonstrated capability is **truthful, coherent,
governable, and externally defensible**.

The platform currently presents two operator HTTP surfaces with divergent security postures,
mounted routes that return fabricated values, orphaned-but-implemented capabilities, and a
fragmented security estate. The demonstration narrative inherited from ALPHA-DEMO carries beats
that cannot all be proven, shown, and explained without qualification. This programme closes
that distance before any external showcase.

## Programme Intent (scope admission rule)

DEMO-ALIGNMENT is **not** a feature programme, **not** a platform expansion programme, and
**not** a general technical-debt programme. It is a Demonstration Readiness, Truthfulness,
Narrative Alignment, and Operational Coherence programme.

Every work item admitted into the programme must answer:

> Does this materially improve the truthfulness, coherence, credibility, or operability of the
> demonstration?

If the answer is no, it belongs elsewhere.

## Programme Principles

| # | Principle | Statement |
|---|---|---|
| **DA-P1** | Demonstrations Must Be True | Where conflict exists between visual appeal, convenience, or narrative simplicity and truthfulness, traceability, or governance — **truthfulness wins. Always.** |
| **DA-P2** | AP-1 Inherited (Governing) | AP-1 Truthful Demonstration is inherited from ALPHA-DEMO as a **governing** programme principle, not merely a constraint: unknowns render as unknowns; failures render as failures; nothing displayed is invented. |
| **DA-P3** | Additive Baseline Discipline | AP-6 inherited: the committed repository state is authoritative; changes are additive, traceable, and demonstration-justified. Certification evidence riding on runtime endpoints is additive-only; historical records are never edited. |
| **DA-P4** | No Explanation Dependency | The demonstration must run repeatedly without explanatory caveats, verbal qualification, known fabrication, or known divergence. |

## Intended Outcomes (capability-oriented)

1. **O-1 Single Operator Origin** — one governable HTTP origin (sutarti) carrying authentication,
   the operator API, and the served Presence UI; `chorais web` retired as superceded.
2. **O-2 Truthful Surfaces** — fabrication eliminated from all mounted surfaces; every displayed
   value traceable to real runtime state.
3. **O-3 Real Runtime Pathways** — every demonstrated capability executes through actual runtime
   pathways (Chord execution, governance evidence, provider execution, memory writes, trace
   receipts). No mocked routes; no surrogate routes.
4. **O-4 Demonstrable Recovered Capability** — orphaned but demonstration-relevant capability
   (mesh, lattice telemetry, runtime metrics, chaos, fabric visualisation) wired where
   demonstrable, or explicitly dispositioned.
5. **O-5 Narrative Alignment** — every demo beat, showcase, storyline, and assertion provable,
   showable, and explainable; failures fixed, deferred, or removed by recorded disposition.
6. **O-6 Demonstration Provenance Integrity** — every claim made during the demonstration
   traceable to live runtime state, recorded evidence, or a governed determination. No
   demonstrator relies on explanatory caveats, verbal qualification, known fabrication, or known
   divergence to explain behaviour.

## Major Constraints

- **AD-DA-02 baseline freeze (2026-11-23):** the official DEMO-ALIGNMENT baseline is the
  ALPHA-DEMO Closure State + DEMO-ALIGNMENT Programme Open State. Work packages are admissible
  only as Truthfulness Correction, Alignment Correction, Readiness Improvement, Defect
  Remediation, Evidence Generation, or Governance Preservation; new features, platform
  expansion, speculative capability, research, architecture experimentation, and convenience
  refactoring are excluded by default unless separately authorised. Priority order on conflict:
  Truthfulness > Governance > Evidence > Readiness > Convenience. Verbatim record:
  `AUTHORITY-AD-DA-02-BASELINE-FREEZE.md`.
- **AD-DA-01 pre-promotion execution (2026-11-23):** CAND-0146 work packages may be implemented,
  validated, integrated, burned-in, and evidenced ahead of formal ADR promotion; no such activity
  constitutes architectural ratification. Verbatim record:
  `AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md`.
- **Inherited standing constraints carried unlifted** (attach from the closed ALPHA-DEMO posture
  until separately dispositioned; full citations in `programme-debt-register.md` §B):
  ADR-RX-01 standing pause; post-closure cluster activation requires separate authority; O-R10
  consensus-before-arbitration; DP-7 provider-validation claim boundary; XM8 freeze discipline;
  HITL-3 reference-corpus sentinels; thirteen ECOS-F standing pauses (Lattice DF-B/DF-C
  uncommissioned per ADR-0142 AD-05).
- **Protected areas** unchanged: `docs/adr/`, `docs/design/`, `docs/architecture/`
  approval-required; `archive/` always protected (fugue-config.yaml `protected:`).
- **Deferred ALPHA-DEMO debt is not silently absorbed**: A2 (Sutarti cross-node stubs), A3
  (suite-green), A4 (XM8 E3 re-freeze) retain their recorded external destinations; any touch by
  this programme is an explicit recorded re-route.
- **ADR promotion remains an external authority act**; candidates are generated into
  `.fugue/work/adr-candidates/` only.
- **Consolidation is staged**: nothing deleted until burn-in completes; unneeded routes are
  "not ported", not removed (CAND-0146 standing rule).

## Architecture Decisions In Scope

- **CAND-0146** — "Consolidate Operator HTTP Surfaces into Sutarti and Retire Chorais Web"
  (`.fugue/work/adr-candidates/`), re-housed into this programme at open (origin amended from
  strategic-work). Its disposition is an external authority act; its staged phases P1–P7 map to
  tranches :1/:3/:4 per the tranche map.

## Successor Direction

Completion feeds the demonstration itself. The follow-on (external delivery / demonstration
execution, DX maturation, further lattice evolution) remains reserved to a recorded authority
act, per the ALPHA-DEMO closure act's successor considerations.

## Successor Statement (from authority guidance)

> DEMO-ALIGNMENT succeeds when the demonstration no longer depends on explanation.
>
> All displayed information is truthful.
> All demonstrated capabilities are real.
> All narrative claims are supported by evidence.
> All unresolved weaknesses are explicitly dispositioned.
> The platform presented to an external audience is the platform that actually exists.

---

*End of charter. Arterfacts generated under programme-open (2026-11-23) per the recorded
authority act.*
