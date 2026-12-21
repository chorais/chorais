# FM-M9 Promotion Record — Official Governance and Agent-Skill Integration

**Instrument:** AUTHORITY-FUGUE-FM-M9-OFFICIAL-GOVERNANCE-AND-AGENT-SKILL-PROMOTION-ADDENDUM-01 (recorded verbatim in this directory)
**Parent:** AUTHORITY-FUGUE-FM-M9-ROLE-APPROPRIATE-PRODUCTION-CONFORMANCE-METHODOLOGY-ADOPTION-01
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-21
**Scope:** Additive methodology integration and governance promotion only (addendum §7 — no product-source changes, no new CLI/web/API functionality, no automatic exposure of test-only capabilities, no security or governance weakening, no standing-pause change, no FCQR concern mutation, no XM8 re-freeze, no historical rewriting, no remote push).

## 1. Destination assessment (FM9-P-D01)

The official Fugue governance and agent-instruction surfaces were inspected:

- `fugue-governance` — the shared governance core read at session start by
  fugue-initialise, fugue-startup and fugue-tranche-open; its §8 methodology
  subsections are the authoritative agent-facing methodology surface.
- `fugue-tranche-closure` — the tranche-completion workflow skill; its
  Phase 7 Capability Reconstruction is the point where accepted
  capabilities are dispositioned at closure.
- `fugue-reconcile` — the reconciliation skill; its capability disposition
  phase consults recorded outputs against declared work.

Selection follows the FM-M8 precedent (minimum authoritative integration
points): the governance core carries the standing principle and adopted
controls; the tranche-completion and reconciliation skills carry
consultation guidance at the workflow points that disposition
capabilities. No competing methodology authority is created (FM9-P11);
`fugue-tranche-open`, `fugue-governance/work-model.md` and all other
methodology contracts are untouched (FM9-P12).

## 2. Changed-surface register (FM9-P-D02)

| Surface | Repository | Change | Version |
|---|---|---|---|
| `agents/skills → .agents/skills` `fugue-governance/SKILL.md` | chorais (`.agents/skills/`) and fugue (`agents/`) | New §8 subsection "Production-Surface Conformance (FM-M9)" (standing principle, role-appropriate surfaces, no-automatic-exposure, exception precedence, tranche-completion controls, golden/dark interpretation); appended changelog v1.9 | 1.8 → 1.9 |
| `fugue-tranche-closure/SKILL.md` | both, byte-identical | New Phase 7 subsection "Production-Surface Conformance Reconciliation (FM-M9)" (PC-1..PC-6 consultation, no silent promotion, PC-5 Authority-record + successor ownership, no automatic exposure); newest-first changelog v1.2 | 1.1 → 1.2 |
| `fugue-reconcile/SKILL.md` | both, byte-identical | New gate subsection "Production-Surface Conformance Gates (FM-M9)" (consultation at capability disposition, gaps reported with evidence/ownership/Authority disposition, no-automatic-exposure); newest-first changelog v1.5 | 1.4 → 1.5 |

Equivalence: all three amended chorais copies are byte-identical (`cmp`
verified) to their fugue `agents/` counterparts, preserving the FM-M8
dual-repository distribution precedent. The ratified FM-M9 instrument and
this promotion addendum remain the authoritative methodology sources
(FM9-P03).

## 3. Acceptance matrix (FM9-P-D05)

| Gate | Result | Evidence |
|---|---|---|
| FM9-P01 | PASS | Governance destination: `fugue-governance/SKILL.md` §8 (this record §1) |
| FM9-P02 | PASS | Skill destinations: fugue-tranche-closure Phase 7; fugue-reconcile capability-disposition gate (§1) |
| FM9-P03 | PASS | Ratified instrument + promotion addendum recorded verbatim in `.fugue/history/governance/FM-M9/`; unchanged |
| FM9-P04 | PASS | FM-M9 discoverable from the governance core (read at session start by initialise/startup/tranche-open) and indexed in `FM-M9-INDEX.md` |
| FM9-P05 | PASS | Agent-facing tranche-completion guidance in fugue-tranche-closure Phase 7 (addendum §4 rule conveyed) |
| FM9-P06 | PASS | Role-appropriate surface model preserved in the governance subsection |
| FM9-P07 | PASS | No-automatic-exposure prohibition stated in all three amended surfaces |
| FM9-P08 | PASS | Security/governance/platform exception precedence preserved in the governance subsection |
| FM9-P09 | PASS | PC-5 downstream-dependency contract (successor owner + successor acceptance obligation) preserved in tranche-closure, reconcile and governance text |
| FM9-P10 | PASS | Golden/dark/mock evidence classifications preserved (E1..E9 retained; "some tests must remain tests") |
| FM9-P11 | PASS | Single methodology authority: consultation-only guidance, no duplicated or competing rules; minimum integration points only |
| FM9-P12 | PASS | FM-M7 and all other methodology contracts unchanged; no other skill or `work-model.md` modified; FM-M8 files untouched |

**12/12 PASS.**

## 4. Boundaries and verification

- Verification is documentation/instruction-resolution based (addendum §6);
  no live provider invocation was performed and none was required.
- Additive only: no existing rule, record class, lifecycle or methodology
  contract modified or weakened; existing FM-M9 adoption record
  (`FM-M9-ADOPTION-RECORD-01.md`) preserved unmodified.
- Evidence return (FM9-P-D01..D06):
  `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/FM-M9-PROMOTION-EVIDENCE-01.md`.
- Posture: all thirteen standing pauses binding; FCQR unchanged
  (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED); XM8
  43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b /
  405 / X.M.8 / LOCKED untouched; local commits only; no remote push.
